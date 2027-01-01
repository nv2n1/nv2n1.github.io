---
title: "ssa2srt(1)"
name: "ssa2srt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssa2srt/"
description: "ssa2srt – convert SubStation Alpha (SSA) subtitles to SubRip (SRT)"
---

<p>ssa2srt – convert SubStation Alpha (SSA) subtitles to SubRip (SRT)</p> <h2>Syntax</h2>
<p><b>ssa2srt</b> [<i>file</i>...]</p> <h2>Description</h2>
<p>ssa2srt is a rudimentary script to extract the text messages from an SSA file and write it out again in SRT format. Since SRT does not know any extensive styleformatting, fonts, colors or positions, conversion to SRT is usually lossy.</p>
<p>If no filenames are specified, stdin is read. Output always occurs to stdout.</p> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
