---
title: "pcmdiff(1)"
name: "pcmdiff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcmdiff/"
description: "pcmdiff – proof-of-concept raw PCM deltifier"
---

<p>pcmdiff – proof-of-concept raw PCM deltifier</p> <h2>Syntax</h2>
<p><b>pcmdiff</b> <i>file1</i> <i>file2</i> <b>&gt;</b><i>file3</i></p> <h2>Description</h2>
<p>pcmdiff will compute the arithmetic difference between the raw PCM files <i>file1</i> and <i>file2</i> and write it to stdout. This allows one to make the degradation that inherently comes with lossy audio formats, audible.</p> <h2>Examples</h2>
<pre>	oggenc -q0 -o test.ogg test.wav;
	oggdec -o test2.wav test.ogg;
	pcmdiff test.wav test2.wav &gt;delta.wav;</pre> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
