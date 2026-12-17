"""
The site's narrated overview video, made with krrollywood
(https://github.com/cram2/krrollywood): a Minto pyramid told in krrollywood's animated
look, with the benchmark's numbers and the robots' footage as its exhibits.

Run it in krrollywood's environment (its ``narrator`` and ``animation`` extras, and the
Kokoro model files in its cache, as krrollywood's README says):

    python tools/video/do_causality_video.py

It writes ``docs/assets/videos/do_causality_overview.mp4``.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import timedelta
from pathlib import Path

from krrood_image.color import Color
from manim import LEFT, UP, FadeIn, GrowFromEdge, VGroup

from krrollywood.animation import AnimatedScene
from krrollywood.encoding import VideoFile
from krrollywood.footage import Framing, ViewOfTheRun
from krrollywood.footage_playback import FootagePlayback
from krrollywood.lettering import PredefinedTypeface
from krrollywood.manim_drawing import (
    ManimAnimationStep,
    ManimChapterHeader,
    ManimHeadline,
    ManimHorizontalBarChart,
    ManimRenderer,
    ManimScenePainter,
    ManimScenePainting,
    ManimScenePoint,
)
from krrollywood.manim_paintings import ManimTitleCard
from krrollywood.narration import NarratedLine, NarratedScene, Storyboard
from krrollywood.overlays import ProgressBar
from krrollywood.production import VideoProduction
from krrollywood.pyramid import (
    EvidencedIdea,
    InductiveGrouping,
    InductiveOrder,
    MintoPyramid,
    PyramidEvidence,
    PyramidExhibit,
    PyramidIntroduction,
    SummarisingIdea,
)
from krrollywood.pyramid_paintings import ManimPyramidLook
from krrollywood.pyramid_storyboard import PyramidNarrative
from krrollywood.slides import TabularDataRow, TabularDataSlide
from krrollywood.speech import KokoroTextToSpeech, TextToSpeech
from krrollywood.theme import PredefinedVideoTheme, VideoTheme
from krrollywood.timeline import TimelineStyle

ROOT = Path(__file__).resolve().parents[2]
VIDEOS = ROOT / "docs" / "assets" / "videos"
PAUSE = timedelta(seconds=0.5)

THEME = VideoTheme(
    page=Color.from_hexadecimal(hexadecimal_color="#0E1726"),
    text=Color.from_hexadecimal(hexadecimal_color="#EFEFEF"),
    muted=Color.from_hexadecimal(hexadecimal_color="#9AA7B8"),
    hairline=Color.from_hexadecimal(hexadecimal_color="#3B4A61"),
    panel=Color.from_hexadecimal(hexadecimal_color="#16233A"),
    marker=Color.from_hexadecimal(hexadecimal_color="#1B3A66"),
    accent=Color.from_hexadecimal(hexadecimal_color="#338CED"),
    alert=Color.from_hexadecimal(hexadecimal_color="#E76624"),
    syntax=PredefinedVideoTheme.DARK.syntax,
    typeface=PredefinedTypeface.DEJAVU,
)
"""
The site's colours: a navy page, its blue as the accent, orange for what goes wrong.
"""

# %% an animated chart, for the benchmark's exhibit


@dataclass(kw_only=True)
class ValidAnswerBars(ManimScenePainting):
    """
    The share of cause-effect questions each learner answers with a valid adjustment
    set, as bars grown on the one beat of its fact.
    """

    heading: str
    """
    What the bars show, in the corner.
    """

    learners: tuple[str, ...]
    """
    The learners, from the top bar down.
    """

    shares: tuple[float, ...]
    """
    Each learner's share, from 0 to 1.
    """

    highlighted: int = 0
    """
    Which bar is drawn in the accent colour; the others are muted.
    """

    def beats(self, *, painter: ManimScenePainter, theme: VideoTheme) -> list[tuple[ManimAnimationStep, ...]]:
        painter.add(ManimChapterHeader(number="↗", title=self.heading, theme=theme).built())
        colors = tuple(theme.accent if index == self.highlighted else theme.hairline for index in range(len(self.shares)))
        chart = ManimHorizontalBarChart(
            values=self.shares,
            labels=self.learners,
            colors=colors,
            origin=ManimScenePoint(x=-1.2, y=1.9),
            scale=6.0,
            reading="{:.0%}",
            theme=theme,
        ).drawn()
        caption = (
            ManimHeadline(words="valid adjustment sets, linear non-Gaussian data", size=20, color=theme.muted, theme=theme)
            .built()
            .next_to(VGroup(chart.bars, chart.names), UP, buff=0.35)
        )
        steps = (
            ManimAnimationStep(length=timedelta(seconds=0.6), drawn=(FadeIn(chart.names, shift=UP * 0.1), FadeIn(caption))),
            ManimAnimationStep(length=timedelta(seconds=1.6), drawn=tuple(GrowFromEdge(bar, LEFT) for bar in chart.bars)),
            ManimAnimationStep(length=timedelta(seconds=0.6), drawn=(FadeIn(chart.readings),)),
        )
        return [steps, *[(ManimAnimationStep(),) for _ in range(painter.beat_count - 1)]]


# %% the exhibits


def footage(*, name: str, starts_at: float, length: float, speed: float, caption_band: int = 0) -> FootagePlayback:
    """
    :param name: The site's video it is cut from.
    :param starts_at: Second of the recording the stretch starts at.
    :param length: Seconds of the recording the stretch runs for.
    :param speed: Recorded seconds per second played.
    :param caption_band: Pixels of the recording's own caption band at its bottom, cut off
        so they do not collide with the video's subtitles.
    :return: The stretch, filling the frame.
    """
    return FootagePlayback(
        full_view=ViewOfTheRun(
            video=VideoFile(path=VIDEOS / f"{name}.mp4"),
            starts_at=timedelta(seconds=starts_at),
            framing=Framing(bottom=caption_band),
        ),
        length=timedelta(seconds=length),
        speed=speed,
        theme=THEME,
    )


def benchmark_table() -> TabularDataSlide:
    """
    :return: What became of every benchmark run.
    """
    return TabularDataSlide(
        title="33,730 benchmark runs with known truth",
        rows=(
            TabularDataRow(row_name="finished", value="30,069"),
            TabularDataRow(row_name="refused, with the reason", value="3,189"),
            TabularDataRow(row_name="hit the 30-minute limit", value="472"),
            TabularDataRow(row_name="failed", value="0"),
        ),
        held_for=timedelta(seconds=2),
        theme=THEME,
    )


def networks_table() -> TabularDataSlide:
    """
    :return: Adjacency F1 of cram's FCI and the best of Tetrad and pcalg on real networks.
    """
    return TabularDataSlide(
        title="Finding the true edges, real networks, 20,000 rows",
        rows=(
            TabularDataRow(row_name="asia: cram's FCI / best of Tetrad and pcalg", value="0.88 / 0.86"),
            TabularDataRow(row_name="sachs: cram's FCI / best of Tetrad and pcalg", value="0.96 / 0.91"),
            TabularDataRow(row_name="child: cram's FCI / best of Tetrad and pcalg", value="0.93 / 0.89"),
        ),
        held_for=timedelta(seconds=2),
        theme=THEME,
    )


def learner_bars(*, voice: TextToSpeech, fact: str) -> AnimatedScene:
    """
    :param voice: Who says the fact, which paces the bars.
    :param fact: What is said over the bars.
    :return: The valid-answer shares of six learners on linear non-Gaussian data.
    """
    return AnimatedScene(
        renderer=ManimRenderer(
            painting=ValidAnswerBars(
                heading="Each learner is best where its assumptions hold",
                learners=("DirectLiNGAM", "Exact search (BIC)", "CAM-UV", "BOSS (BIC)", "PC (Fisher z)", "FCI (Fisher z)"),
                shares=(0.99, 0.55, 0.53, 0.50, 0.36, 0.22),
            ),
            theme=THEME,
        ),
        lines=(NarratedLine(written=fact),),
        voice=voice,
        pause=PAUSE,
        held_after=timedelta(seconds=1.0),
    )


# %% the message


def pyramid(*, voice: TextToSpeech) -> MintoPyramid:
    """
    :param voice: Who says the lines, which paces the animated exhibit.
    :return: The message of the site: the question, the answer and the evidence under it.
    """
    lingam_fact = (
        "On linear non-Gaussian data, DirectLiNGAM answers 99 percent of the questions "
        "with a valid adjustment set. No other learner reaches 56."
    )
    return MintoPyramid(
        introduction=PyramidIntroduction(
            situation="A robot learns from what it has done: which grasps held, which pours spilled, which picks lifted.",
            complication="But what it sees mixes the effect of its own actions with everything else going on. Seeing is not doing.",
            question="How can a robot know what its actions cause, and trust the answer?",
        ),
        governing_thought=SummarisingIdea(
            statement="Learn the causal graph from the robot's own data, and compute the effect of each action exactly, with a causal circuit.",
            support=InductiveGrouping(
                question="What makes that work?",
                kind="pieces",
                order=InductiveOrder.STRUCTURE,
                ideas=(
                    EvidencedIdea(
                        statement="A causal circuit gives the exact effect of an action, or refuses to guess.",
                        evidence=(
                            PyramidEvidence(
                                fact="One pass through the circuit gives the chance of the outcome when the robot sets the cause itself.",
                                source="CRAM pull request 254",
                            ),
                            PyramidEvidence(
                                fact="When the data leave the effect open, it answers with a range, or refuses and says why.",
                                source="CRAM pull requests 845 and 884",
                            ),
                        ),
                    ),
                    SummarisingIdea(
                        statement="The graph comes from the learner whose assumptions fit the data.",
                        support=InductiveGrouping(
                            question="How do we know which learner to trust?",
                            kind="findings",
                            order=InductiveOrder.DEGREE,
                            ideas=(
                                EvidencedIdea(
                                    statement="Ten learning algorithms were compared on the same datasets, with the true graph known.",
                                    evidence=(
                                        PyramidExhibit(
                                            fact="Of 33,730 runs, every one is counted: none failed, and each refusal names its reason.",
                                            exhibit=benchmark_table(),
                                        ),
                                    ),
                                ),
                                EvidencedIdea(
                                    statement="Each learner is best where its assumptions hold.",
                                    evidence=(PyramidExhibit(fact=lingam_fact, exhibit=learner_bars(voice=voice, fact=lingam_fact)),),
                                ),
                                EvidencedIdea(
                                    statement="On real networks with hidden causes, cram's FCI beats the reference tools.",
                                    evidence=(
                                        PyramidExhibit(
                                            fact="It finds the true edges best on asia, sachs and child, against Tetrad and pcalg, and it is the fastest.",
                                            exhibit=networks_table(),
                                        ),
                                    ),
                                ),
                            ),
                        ),
                    ),
                    SummarisingIdea(
                        statement="It works on real robot plans.",
                        support=InductiveGrouping(
                            question="Where?",
                            kind="robots",
                            order=InductiveOrder.STRUCTURE,
                            ideas=(
                                EvidencedIdea(
                                    statement="A Panda finds why a cube slipped, corrects the cause, and stacks it on the retry.",
                                    evidence=(
                                        PyramidExhibit(
                                            fact="In tower one, each cube slipped once. The circuit named the parameter to blame, and every retry stacked.",
                                            exhibit=footage(name="panda_updated_iteration", starts_at=4, length=36, speed=2.0),
                                        ),
                                    ),
                                ),
                                EvidencedIdea(
                                    statement="An HSR's diagnosis names every cause of a lost grasp, even in the middle of a pour.",
                                    evidence=(
                                        PyramidExhibit(
                                            fact="With wet fingers the cup slips out. The diagnosis lists friction, squeeze and the tilt of the pour, with their values.",
                                            exhibit=footage(name="pour_wet_cup_slips", starts_at=0, length=31, speed=1.5, caption_band=106),
                                        ),
                                    ),
                                ),
                                EvidencedIdea(
                                    statement="Tracy explains its picks from clutter, live, from three hundred recorded attempts.",
                                    evidence=(
                                        PyramidExhibit(
                                            fact="Each card answers one causal question in plain words, and a failed pick gets a step by step diagnosis.",
                                            exhibit=footage(name="tracy_causal_diagnosis", starts_at=40, length=64, speed=4.0),
                                        ),
                                    ),
                                ),
                            ),
                        ),
                    ),
                ),
            ),
        ),
    )


# %% the video


def title_scene(*, voice: TextToSpeech, heading: str, standfirst: str, line: NarratedLine) -> NarratedScene:
    """
    :return: A title card, the line said over it.
    """
    lines = (line,)
    return NarratedScene(
        role_taker=AnimatedScene(
            renderer=ManimRenderer(painting=ManimTitleCard(heading=heading, standfirst=standfirst), theme=THEME),
            lines=lines,
            voice=voice,
            pause=PAUSE,
            held_after=timedelta(seconds=1.0),
        ),
        lines=lines,
    )


def production(*, voice: TextToSpeech) -> VideoProduction:
    """
    :param voice: Who says the lines.
    :return: The title, the pyramid in the animated look, and the address of the site.
    """
    look = ManimPyramidLook(voice=voice, theme=THEME, held_after=timedelta(seconds=1.0))
    told = PyramidNarrative(pyramid=pyramid(voice=voice), look=look).storyboard()
    opening = title_scene(
        voice=voice,
        heading="do(causality)",
        standfirst="Robots that know what their actions cause",
        line=NarratedLine(written="do causality: robots that know what their actions cause.", spoken="Do causality. Robots that know what their actions cause."),
    )
    closing = title_scene(
        voice=voice,
        heading="do(causality)",
        standfirst="narenvasant.github.io/do-causality",
        line=NarratedLine(
            written="Every number, chart and robot run is on the site, linked to the pull request that measured it.",
        ),
    )
    storyboard = Storyboard(scenes=[opening, *told.scenes, closing], pause=told.pause, lead=told.lead, tail=told.tail)
    return VideoProduction(
        storyboard=storyboard,
        voice=voice,
        timeline_style=TimelineStyle(overlays=[ProgressBar(theme=THEME)]),
    )


if __name__ == "__main__":
    production(voice=KokoroTextToSpeech()).written_to(path=VIDEOS / "do_causality_overview.mp4")
