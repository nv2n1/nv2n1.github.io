---
title: "apertium-tagger(1)"
name: "apertium-tagger"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apertium-tagger/"
description: "apertium-tagger – part-of-speech tagger and trainer for Apertium"
---

<p><code>apertium-tagger</code> – part-of-speech tagger and trainer for Apertium</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apertium-tagger</code></td> <td>[<var>options</var>] <code>-g</code> <var>serialized_tagger</var> [<var>input</var> [<var>output</var>]]</td> </tr>
</table><table> <tr> <td><code>apertium-tagger</code></td> <td>[<var>options</var>] <code>-r</code> <var>iterations corpus serialized_tagger</var></td> </tr>
</table><table> <tr> <td><code>apertium-tagger</code></td> <td>[<var>options</var>] <code>-s</code> <var>iterations dictionary corpus tagger_spec serialized_tagger</var> <var>tagged_corpus untagged_corpus</var></td> </tr>
</table><table> <tr> <td><code>apertium-tagger</code></td> <td>[<var>options</var>] <code>-s</code> <code>0</code> <var>dictionary tagger_spec serialized_tagger tagged_corpus untagged_corpus</var></td> </tr>
</table><table> <tr> <td><code>apertium-tagger</code></td> <td>[<var>options</var>] <code>-s</code> <code>0</code> <code>-u</code> <var>model serialized_tagger tagged_corpus</var></td> </tr>
</table><table> <tr> <td><code>apertium-tagger</code></td> <td>[<var>options</var>] <code>-t</code> <var>iterations dictionary corpus tagger_spec serialized_tagger</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>apertium-tagger</code> is the application responsible for the apertium part-of-speech tagger training or tagging, depending on the calling options. This command only reads from the standard input if the option <code>--tagger</code> or <code>-g</code> is used.</p> <h2>MODES</h2>
<dl> 
<dt><code>-g</code>, <code>--tagger</code></dt> 
<dd>Tags input text by means of Viterbi algorithm.</dd> 
<dt><code>-r</code> <var>n</var>, <code>--retrain</code> <var>n</var></dt> 
<dd>Retrains the model with <var>n</var> additional Baum-Welch iterations (unsupervised). This option is incompatible with <code>-u</code> (<code>--unigram</code>)</dd> 
<dt><code>-s</code> <var>n</var>, <code>--supervised</code> <var>n</var></dt> 
<dd>Initializes parameters against a hand-tagged text (supervised) through the maximum likelihood estimate method, then performs <var>n</var> iterations of the Baum-Welch training algorithm (unsupervised). The CRP argument can be omitted only when <var>n</var> = 0.</dd> 
<dt><code>-t</code> <var>n</var>, <code>--train</code> <var>n</var></dt> 
<dd>Initializes parameters through Kupiec's method (unsupervised), then performs <var>n</var> iterations of the Baum-Welch training algorithm (unsupervised).  </dd>
</dl> <h2>MODELS</h2>
<dl> 
<dt><code>-u</code>, <code>--unigram=MODEL</code></dt> 
<dd>use unigram algorithm MODEL from &lt;https://coltekin.net/cagri/papers/trmorph-tools.pdf&gt;</dd> 
<dt><code>-w</code>, <code>--sliding-window</code></dt> 
<dd>use the Light Sliding Window algorithm</dd> 
<dt><code>-x</code>, <code>--perceptron</code></dt> 
<dd>use the averaged perceptron algorithm  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><code>-d</code>, <code>--debug</code></dt> 
<dd>Print error (if any) or debug messages while operating.</dd> 
<dt><code>-e,</code> <code>--skip-on-error</code></dt> 
<dd>Used with <code>-xs</code> to ignore certain types of errors with the training corpus</dd> 
<dt><code>-f</code>, <code>--first</code></dt> 
<dd>Used in conjunction with <code>-g</code> (<code>--tagger</code>) makes the tagger give all lexical forms of each word, with the chosen one in the first place (after the lemma)</dd> 
<dt><code>-m</code>, <code>--mark</code></dt> 
<dd>Mark disambiguated words.</dd> 
<dt><code>-p</code>, <code>--show-superficial</code></dt> 
<dd>Prints the superficial form of the word along side the lexical form in the output stream.</dd> 
<dt><code>-z</code>, <code>--null-flush</code></dt> 
<dd>Used in conjunction with <code>-g</code> (<code>--tagger</code>) to flush the output after getting each null character.</dd> 
<dt><code>--help</code></dt> 
<dd>Display a help message.  </dd>
</dl> <h2>FILES</h2>
<p>These are the kinds of files used with each option:</p>
<dl> 
<dt><var>dictionary</var></dt> 
<dd>Full expanded dictionary file</dd> 
<dt><var>corpus</var></dt> 
<dd>Training text corpus file</dd> 
<dt><var>tagger_spec</var></dt> 
<dd>Tagger specification file, in XML format</dd> 
<dt><var>serialized_tagger</var></dt> 
<dd>Tagger data file, built in the training and used while tagging</dd> 
<dt><var>tagged_corpus</var></dt> 
<dd>Hand-tagged text corpus</dd> 
<dt><var>untagged_corpus</var></dt> 
<dd>Untagged text corpus, morphological analysis of hand-tagged corpus to use both jointly with <code>-s</code> option</dd> 
<dt><var>input</var></dt> 
<dd>Input file, stdin by default</dd> 
<dt><var>output</var></dt> 
<dd>Output file, stdout by default</dd>
</dl> <h2>SEE ALSO</h2>
<p>apertium(1), lt-comp(1), lt-expand(1), lt-proc(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005, 2006 Universitat d'Alacant / Universidad de Alicante. This is free software. You may redistribute copies of it under the terms of <a href="https://www.gnu.org/licenses/gpl.html">the GNU General Public License</a>.</p> <h2>BUGS</h2>
<p>Many... lurking in the dark and waiting for you!</p>
