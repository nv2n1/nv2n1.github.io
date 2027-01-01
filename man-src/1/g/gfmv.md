---
title: "gfmv(1)"
name: "gfmv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfmv/"
description: "gfmv – move (rename) Gfarm file"
---

<p>gfmv – move (rename) Gfarm file</p> <h2>SYNOPSIS</h2>
<p>gfmv [options] src dest-file</p><p>gfmv [options] src... dest-dir</p><h2>DESCRIPTION</h2>
<p>In its first form, <b>gfmv</b> renames a Gfarm file from <i>src</i> to <i>dest-file</i>.</p>
<p>In its second form, <b>gfmv</b> moves Gfarm files, which are specified by the <i>src</i> parameter, to under the existing <i>dest-dir</i>.</p> <h2>OPTIONS</h2>
<p><b>-f</b></p>
<p>Do not prompt before overwriting not-writable files.</p>
<p><b>-i</b></p>
<p>Prompt before overwriting.</p>
<p><b>-x</b></p>
<p>Do not allow moving a directory between different directory quota settings. If this option is not specified, gfmv tries to emulate such moving by recursively creating the directory hierarchy.</p>
<p><b>-?</b></p>
<p>Displays a list of command options.</p>
