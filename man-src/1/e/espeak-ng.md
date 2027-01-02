---
title: "espeak-ng(1)"
name: "espeak-ng"
section: "1"
letter: "e"
url: "/docs/linux/man/1-espeak-ng/"
description: "espeak-ng – A multi-lingual software speech synthesizer."
---

<p><b>espeak-ng</b> - A multi-lingual software speech synthesizer.</p> <h2>SYNOPSIS</h2>
<pre><code>espeak-ng [options] [words]</code></pre><h2>DESCRIPTION</h2>
<p><b>espeak-ng</b> is a software speech synthesizer for English, and some other languages.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the espeak library version and the location of the espeak voice data.</dd> 
<dt><b>-f &lt;text file&gt;</b></dt> 
<dd>Text file to speak.</dd> 
<dt><b>--stdin</b></dt> 
<dd>Read text input from stdin till to the end of a stream at once.</dd>
</dl>
<p>If neither -f nor --stdin are provided, then &lt;words&gt; from parameter are spoken, or text is spoken from stdin, read separately one line by line at a time.</p>
<dl> 
<dt><b>-d &lt;device&gt;</b></dt> 
<dd>Use the specified device to speak the audio on. If not specified, the default audio device is used.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet, don't produce any speech (may be useful with -x).</dd> 
<dt><b>-a &lt;integer&gt;</b></dt> 
<dd>Amplitude, 0 to 200, default is 100.</dd> 
<dt><b>-g &lt;integer&gt;</b></dt> 
<dd>Word gap. Pause between words, units of 10ms at the default speed.</dd> 
<dt><b>-k &lt;integer&gt;</b></dt> 
<dd>Indicate capital letters with: 1=sound, 2=the word &quot;capitals&quot;, higher values = a pitch increase (try -k20).</dd> 
<dt><b>-l &lt;integer&gt;</b></dt> 
<dd>Line length. If not zero (which is the default), consider lines less than this length as end-of-clause.</dd> 
<dt><b>-p &lt;integer&gt;</b></dt> 
<dd>Pitch adjustment, 0 to 99, default is 50.</dd> 
<dt><b>-s &lt;integer&gt;</b></dt> 
<dd>Speed in words per minute, default is 175.</dd> 
<dt><b>-v &lt;voice name&gt;</b></dt> 
<dd>Use voice file of this name from espeak-ng-data/voices. A variant can be specified using <i>voice</i>+<i>variant</i>, such as af+m3.</dd> 
<dt><b>-w &lt;wave file name&gt;</b></dt> 
<dd>Write output to this WAV file, rather than speaking it directly.</dd> 
<dt><b>--split=&lt;minutes&gt;</b></dt> 
<dd>Used with <b>-w</b> to split the audio output into &lt;minutes&gt; recorded chunks.</dd> 
<dt><b>-b</b></dt> 
<dd>Input text encoding, 1=UTF8, 2=8 bit, 4=16 bit.</dd> 
<dt><b>-m</b></dt> 
<dd>Indicates that the text contains SSML (Speech Synthesis Markup Language) tags or other XML tags. Those SSML tags which are supported are interpreted. Other tags, including HTML, are ignored, except that some HTML tags such as</dd> 
<dt><b>-x</b></dt> 
<dd>Write phoneme mnemonics to stdout.</dd> 
<dt><b>-X</b></dt> 
<dd>Write phonemes mnemonics and translation trace to stdout. If rules files have been built with --compile=debug, line numbers will also be displayed.</dd> 
<dt><b>-z</b></dt> 
<dd>No final sentence pause at the end of the text.</dd> 
<dt><b>--stdout</b></dt> 
<dd>Write speech output to stdout.</dd> 
<dt><b>--compile=voicename</b></dt> 
<dd>Compile the pronunciation rules and dictionary in the current directory. =&lt;voicename&lt; is optional and specifies which language is compiled.</dd> 
<dt><b>--compile-debug=voicename</b></dt> 
<dd>Compile the pronunciation rules and dictionary in the current directory as above, but include line numbers, that get shown when -X is used.</dd> 
<dt><b>--ipa</b></dt> 
<dd>Write phonemes to stdout using International Phonetic Alphabet. --ipa=1 Use ties, --ipa=2 Use ZWJ, --ipa=3 Separate with _.</dd> 
<dt><b>--tie=&lt;character&gt;</b></dt> 
<dd>The character to use to join multi-letter phonemes in -x and --ipa output.</dd> 
<dt><b>--path=&lt;path&gt;</b></dt> 
<dd>Specifies the directory containing the espeak-ng-data directory.</dd> 
<dt><b>--pho</b></dt> 
<dd>Write mbrola phoneme data (.pho) to stdout or to the file in --phonout.</dd> 
<dt><b>--phonout=&lt;filename&gt;</b></dt> 
<dd>Write output from -x -X commands and mbrola phoneme data to this file.</dd> 
<dt><b>--punct=&quot;&lt;characters&gt;&quot;</b></dt> 
<dd>Speak the names of punctuation characters during speaking. If =&lt;characters&gt; is omitted, all punctuation is spoken.</dd> 
<dt><b>--sep=&lt;character&gt;</b></dt> 
<dd>The character to separate phonemes from the -x and --ipa output.</dd> 
<dt><b>--voices[=&lt;language code&gt;]</b></dt> 
<dd>Lists the available voices. If =&lt;language code&gt; is present then only those voices which are suitable for that language are listed. If <b>xx-yy</b> language code is passed, then voices with <b>yy</b> of <b>xx</b> language variants are shown with higher priority than just <b>xx</b>. If <b>variant</b> is passed, then all voice variants are shown. If <b>mb</b> or <b>mbrola</b> is passed, then all voices using the MBROLA voice synthesizer are shown. If <b>all</b> is passed, then all eSpeak NG voices, voice variants and MBROLA voices are shown.</dd> 
<dt><b>--voices=&lt;directory&gt;</b></dt> 
<dd>Lists the voices in the specified subdirectory.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>espeak-ng &quot;This is a test&quot;</b></dt> 
<dd>Speak the sentence &quot;This is a test&quot; using the default English voice.</dd> 
<dt><b>espeak-ng -f hello.txt</b></dt> 
<dd>Speak the contents of hello.txt using the default English voice.</dd> 
<dt><b>cat hello.txt | espeak-ng</b></dt> 
<dd>Speak the contents of hello.txt using the default English voice.</dd> 
<dt><b>espeak-ng -x hello</b></dt> 
<dd>Speak the word &quot;hello&quot; using the default English voice, and print the phonemes that were spoken.</dd> 
<dt><b>espeak-ng -ven-us &quot;[[h@'loU]]&quot;</b></dt> 
<dd>Speak the phonemes &quot;h@'loU&quot; using the American English voice.</dd> 
<dt><b>espeak-ng --voices</b></dt> 
<dd>List all voices supported by eSpeak.</dd> 
<dt><b>espeak-ng --voices=en</b></dt> 
<dd>List all voices that speak English (<b>en</b>).</dd> 
<dt><b>espeak-ng --voices=mb</b></dt> 
<dd>List all voices using the MBROLA voice synthesizer.</dd>
</dl> <h2>AUTHOR</h2>
<p>eSpeak NG is maintained by Reece H. Dunn <i>msclrhd@gmail.com</i>. It is based on eSpeak by Jonathan Duddington <i>jonsd@jsd.clara.co.uk</i>.</p>
<p>This manual page is based on the eSpeak page written by Luke Yelavich <i>themuso@ubuntu.com</i> for the Ubuntu project.</p>
