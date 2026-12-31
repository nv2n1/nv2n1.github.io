---

title: "espeak(1)"
name: "espeak"
section: "1"
letter: "e"
url: "/docs/linux/man/1-espeak/"
description: "espeak – A multi-lingual software speech synthesizer."
---

<p>espeak – A multi-lingual software speech synthesizer.</p> <h2>SYNOPSIS</h2>
<pre><code>espeak [options] [&lt;words&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>espeak</b> is a software speech synthesizer for English, and some other languages.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the espeak library version and the location of the espeak voice data.</dd> 
<dt><b>-f &lt;text file&gt;</b></dt> 
<dd>Text file to speak</dd> 
<dt><b>--stdin</b></dt> 
<dd>Read text input from stdin instead of a file</dd> 
<dt>If neither -f nor --stdin, &lt;words&gt; are spoken, or if none then text is spoken from stdin, each line separately.</dt> 
 
<dt><b>-q</b></dt> 
<dd>Quiet, don't produce any speech (may be useful with -x)</dd> 
<dt><b>-a &lt;integer&gt;</b></dt> 
<dd>Amplitude, 0 to 200, default is 100</dd> 
<dt><b>-g &lt;integer&gt;</b></dt> 
<dd>Word gap. Pause between words, units of 10mS at the default speed</dd> 
<dt><b>-k &lt;integer&gt;</b></dt> 
<dd>Indicate capital letters with: 1=sound, 2=the word &quot;capitals&quot;, higher values = a pitch increase (try -k20).</dd> 
<dt><b>-l &lt;integer&gt;</b></dt> 
<dd>Line length. If not zero (which is the default), consider lines less than this length as and-of-clause</dd> 
<dt><b>-p &lt;integer&gt;</b></dt> 
<dd>Pitch adjustment, 0 to 99, default is 50</dd> 
<dt><b>-s &lt;integer&gt;</b></dt> 
<dd>Speed in words per minute, default is 160</dd> 
<dt><b>-v &lt;voice name&gt;</b></dt> 
<dd>Use voice file of this name from espeak-data/voices</dd> 
<dt><b>-w &lt;wave file name&gt;</b></dt> 
<dd>Write output to this WAV file, rather than speaking it directly</dd> 
<dt><b>-b</b></dt> 
<dd>Input text encoding, 1=UTF8, 2=8 bit, 4=16 bit</dd> 
<dt><b>-m</b></dt> 
<dd>Indicates that the text contains SSML (Speech Synthesis Markup Language) tags or other XML tags. Those SSML tags which are supported are interpreted. Other tags, including HTML, are ignored, except that some HTML tags such as &lt;hr&gt; &lt;h2&gt; and &lt;li&gt; ensure a break in the speech.</dd> 
<dt><b>-x</b></dt> 
<dd>Write phoneme mnemonics to stdout</dd> 
<dt><b>-X</b></dt> 
<dd>Write phonemes mnemonics and translation trace to stdout. If rules files have been built with --compile=debug, line numbers will also be displayed.</dd> 
<dt><b>-z</b></dt> 
<dd>No final sentence pause at the end of the text</dd> 
<dt><b>--stdout</b></dt> 
<dd>Write speech output to stdout</dd> 
<dt><b>--compile=voicename</b></dt> 
<dd>Compile the pronunciation rules and dictionary in the current directory. =&lt;voice name&gt; is optional and specifies which language</dd> 
<dt><b>--compile=debug</b></dt> 
<dd>Compile the pronunciation rules and dictionary in the current directory as above, but include line numbers, that get shown when -X is used.</dd> 
<dt><b>--ipa</b></dt> 
<dd>Write phonemes to stdout using International Phonetic Alphabet. --ipa=1 Use ties, --ipa=2 Use ZWJ, --ipa=3 Separate with _</dd> 
<dt><b>--path=&lt;path&gt;</b></dt> 
<dd>Specifies the directory containing the espeak-data directory</dd> 
<dt><b>--pho</b></dt> 
<dd>Write mbrola phoneme data (.pho) to stdout or to the file in --phonout</dd> 
<dt><b>--phonout=&lt;filename&gt;</b></dt> 
<dd>Write output from -x -X commands and mbrola phoneme data to this file</dd> 
<dt><b>--punct=&quot;&lt;characters&gt;&quot;</b></dt> 
<dd>Speak the names of punctuation characters during speaking. If =&lt;characters&gt; is omitted, all punctuation is spoken.</dd> 
<dt><b>--voices[=&lt;language code&gt;]</b></dt> 
<dd>Lists the available voices. If =&lt;language code&gt; is present then only those voices which are suitable for that language are listed.</dd> 
<dt><b>--voices=&lt;directory&gt;</b></dt> 
<dd>lists the voices in the specified subdirectory.</dd>
</dl> <h2>AUTHOR</h2>
<p>eSpeak was written by Jonathan Duddington &lt;jonsd@jsd.clara.co.uk&gt;. The webpage for this package can be found at http://espeak.sourceforge.net/.</p>
<p>This manual page was written by Luke Yelavich &lt;themuso@ubuntu.com&gt;, for the Ubuntu project (but may be used by others).</p>
