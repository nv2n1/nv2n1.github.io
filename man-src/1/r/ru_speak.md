---
title: "ru_speak(1)"
name: "ru_speak"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ru_speak/"
description: "ru_tts – software Russian TTS engine"
---

<p>ru_tts – software Russian TTS engine</p> <h2>SYNOPSIS</h2>
<pre><code>ru_tts [options]
ru_speak [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ru_tts</b> and <b>ru_speak</b> commands.</p>
<p><b>ru_tts</b> is a program that takes Russian text in <b>koi8-r</b> charset on its standard input and produces digital sound stream in the raw linear signed 8-bit 10 kHz format on the standard output.</p>
<p>Symbols ‘+’ and ‘=’ immediately after a vowel in input text are treated as strong and weak stress sign respectively.</p>
<p><b>ru_speak</b> is a simple wrapper around <b>ru_tts</b>. It takes Russian text on its standard input, convert it into the spoken speech and plays produced sound via <b>play</b> utility from the <b>sox</b> package. It accepts input text in the current locale's character encoding taking care of proper recoding.</p> <h2>OPTIONS</h2>
<p>Both programs recognize the same set of options that for convenience can be divided onto several groups.</p> <h2>SPEECH CONTROL OPTIONS</h2>
<p>These options affect general speech parameters. The most of them accept numeric value as an argument. All numeric values serve as factors applied to a default level of the corresponding parameter. Thus, they must be positive numbers and the default value is 1.0. Greater value proportionally increases the parameter level, lesser value proportionally decreases it. Reasonable value range for various options is different, but any out of range value will be automatically reduced to the acceptable range.</p>
<dl> 
<dt><b>-r value</b></dt> 
<dd>Set speech rate factor. Reasonable value range is from 0.2 up to 5.0.</dd> 
<dt><b>-p value</b></dt> 
<dd>Set voice pitch factor. Reasonable value range is from 0.5 up to 3.0.</dd> 
<dt><b>-e value</b></dt> 
<dd>Set speech emotionality factor. Reasonable value range is from 0.0 (absolutely monotone speech without intonations) up to 1.4.</dd> 
<dt><b>-g value</b></dt> 
<dd>Set interclause gaps duration factor. If this value is immediately prepended by one of the following punctuations ‘,’, ‘.’, ‘;’, ‘:’, ‘?’, ‘!’, the factor will be applied only to the gaps implied by that punctuation. If the value is prepended by symbol ‘-’, it will be used for intonational gaps not caused by any punctuation. Otherwise all interclause gaps will be affected. Use this option several times to adjust various gaps. Lower boundary of the reasonable value range is always 0.0, but the upper one greatly depends on the value prepending symbol and actual speech rate.</dd> 
<dt><b>-a</b></dt> 
<dd>Use an alternative (female) voice instead of the default one.</dd>
</dl> <h2>NUMBERS INTERPRETATION CONTROL OPTIONS</h2>
<p>By default point and comma inside a number both are interpreted as decimal separator. But this behaviour can be changed.</p>
<dl> 
<dt><b>-d.</b></dt> 
<dd>Only point should be treated as decimal separator.</dd> 
<dt><b>-d,</b></dt> 
<dd>Only comma should be treated as decimal separator.</dd> 
<dt><b>-d-</b></dt> 
<dd>Disable decimal separators treating. In that case integer and fractional parts will be interpreted as two distinct integer numbers.</dd>
</dl> <h2>PRONUNCIATION DICTIONARY RELATED OPTIONS</h2>
<dl> 
<dt><b>-s path</b></dt> 
<dd>Points location of stress and pronunciation dictionary to use. You may use pronunciation dictionary shipped with the package <b>rulex</b> here.</dd> 
<dt><b>-l file</b></dt> 
<dd>Save words that were not found in the dictionary in specified file. It is useful for dictionary developing. This option does matter only when the pronunciation dictionary itself is used.</dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Show program name and version.</dd> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sox/">sox</a></b>(1), <b><a href="/docs/linux/man/1-aplay/">aplay</a></b>(1), <b>lexholder-ru</b>(1).</p> <h2>AUTHOR</h2>
<p>Igor B. Poretsky &lt;poretsky@mlbox.ru&gt;.</p>
