---
title: "lstmtraining(1)"
name: "lstmtraining"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lstmtraining/"
description: "lstmtraining – Training program for LSTM-based networks."
---

<p>lstmtraining – Training program for LSTM-based networks.</p> <h2>SYNOPSIS</h2>
<pre><code>lstmtraining --continue_from train_output_dir/continue_from_lang.lstm --old_traineddata bestdata_dir/continue_from_lang.traineddata --traineddata train_output_dir/lang/lang.traineddata --max_iterations NNN --debug_interval 0|-1 --train_listfile train_output_dir/lang.training_files.txt --model_output train_output_dir/newlstmmodel</code></pre><h2>DESCRIPTION</h2>
<p>lstmtraining(1) trains LSTM-based networks using a list of lstmf files and starter traineddata file as the main input. Training from scratch is not recommended to be done by users. Finetuning (example command shown in synopsis above) or replacing a layer options can be used instead. Different options apply to different types of training. Read the [training documentation](<b>https://tesseract-ocr.github.io/tessdoc/TrainingTesseract-4.00.html</b>) for details.</p> <h2>OPTIONS</h2>
<p>'--debug_interval '</p>
<p>How often to display the alignment. (type:int default:0)</p>
<p>'--net_mode '</p>
<p>Controls network behavior. (type:int default:192)</p>
<p>'--perfect_sample_delay '</p>
<p>How many imperfect samples between perfect ones. (type:int default:0)</p>
<p>'--max_image_MB '</p>
<p>Max memory to use for images. (type:int default:6000)</p>
<p>'--append_index '</p>
<p>Index in continue_from Network at which to attach the new network defined by net_spec (type:int default:-1)</p>
<p>'--max_iterations '</p>
<p>If set, exit after this many iterations. A negative value is interpreted as epochs, 0 means infinite iterations. (type:int default:0)</p>
<p>'--target_error_rate '</p>
<p>Final error rate in percent. (type:double default:0.01)</p>
<p>'--weight_range '</p>
<p>Range of initial random weights. (type:double default:0.1)</p>
<p>'--learning_rate '</p>
<p>Weight factor for new deltas. (type:double default:0.001)</p>
<p>'--momentum '</p>
<p>Decay factor for repeating deltas. (type:double default:0.5)</p>
<p>'--adam_beta '</p>
<p>Decay factor for repeating deltas. (type:double default:0.999)</p>
<p>'--stop_training '</p>
<p>Just convert the training model to a runtime model. (type:bool default:false)</p>
<p>'--convert_to_int '</p>
<p>Convert the recognition model to an integer model. (type:bool default:false)</p>
<p>'--sequential_training '</p>
<p>Use the training files sequentially instead of round-robin. (type:bool default:false)</p>
<p>'--debug_network '</p>
<p>Get info on distribution of weight values (type:bool default:false)</p>
<p>'--randomly_rotate '</p>
<p>Train OSD and randomly turn training samples upside-down (type:bool default:false)</p>
<p>'--net_spec '</p>
<p>Network specification (type:string default:)</p>
<p>'--continue_from '</p>
<p>Existing model to extend (type:string default:)</p>
<p>'--model_output '</p>
<p>Basename for output models (type:string default:lstmtrain)</p>
<p>'--train_listfile '</p>
<p>File listing training files in lstmf training format. (type:string default:)</p>
<p>'--eval_listfile '</p>
<p>File listing eval files in lstmf training format. (type:string default:)</p>
<p>'--traineddata '</p>
<p>Starter traineddata with combined Dawgs/Unicharset/Recoder for language model (type:string default:)</p>
<p>'--old_traineddata '</p>
<p>When changing the character set, this specifies the traineddata with the old character set that is to be replaced (type:string default:)</p> <h2>HISTORY</h2>
<p>lstmtraining(1) was first made available for tesseract4.00.00alpha.</p> <h2>RESOURCES</h2>
<p>Main web site: <b>https://github.com/tesseract-ocr</b> Information on training tesseract LSTM: <b>https://tesseract-ocr.github.io/tessdoc/TrainingTesseract-4.00.html</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tesseract/">tesseract</a>(1)</p> <h2>COPYING</h2>
<p>Copyright (C) 2012 Google, Inc. Licensed under the Apache License, Version 2.0</p> <h2>AUTHOR</h2>
<p>The Tesseract OCR engine was written by Ray Smith and his research groups at Hewlett Packard (1985-1995) and Google (2006-2018).</p>
