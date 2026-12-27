---
title: "lstmeval(1)"
name: "lstmeval"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lstmeval/"
description: "lstmeval – Evaluation program for LSTM-based networks."
---

<p>lstmeval – Evaluation program for LSTM-based networks.</p> <h2>SYNOPSIS</h2>
<pre><code>lstmeval --model lang.lstm|modelname_checkpoint|modelname_N.NN_NN_NN.checkpoint [--traineddata lang/lang.traineddata] --eval_listfile lang.eval_files.txt [--verbosity N] [--max_image_MB NNNN]</code></pre><h2>DESCRIPTION</h2>
<p>lstmeval(1) evaluates LSTM-based networks. Either a recognition model or a training checkpoint can be given as input for evaluation along with a list of lstmf files. If evaluating a training checkpoint, <i>--traineddata</i> should also be specified. Intermediate training checkpoints can also be used.</p> <h2>OPTIONS</h2>
<p><i>--model FILE</i></p>
<p>Name of model file (training or recognition) (type:string default:)</p>
<p><i>--traineddata FILE</i></p>
<p>If model is a training checkpoint, then traineddata must be the traineddata file that was given to the trainer (type:string default:)</p>
<p><i>--eval_listfile FILE</i></p>
<p>File listing sample files in lstmf training format. (type:string default:)</p>
<p><i>--max_image_MB INT</i></p>
<p>Max memory to use for images. (type:int default:2000)</p>
<p><i>--verbosity INT</i></p>
<p>Amount of diagnosting information to output (0-2). (type:int default:1)</p> <h2>HISTORY</h2>
<p>lstmeval(1) was first made available for tesseract4.00.00alpha.</p> <h2>RESOURCES</h2>
<p>Main web site: <b>https://github.com/tesseract-ocr</b> Information on training tesseract LSTM: <b>https://tesseract-ocr.github.io/tessdoc/TrainingTesseract-4.00.html</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tesseract/">tesseract</a>(1)</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Google, Inc. Licensed under the Apache License, Version 2.0</p> <h2>AUTHOR</h2>
<p>The Tesseract OCR engine was written by Ray Smith and his research groups at Hewlett Packard (1985-1995) and Google (2006-2018).</p>
