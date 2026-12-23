---

title: "prezip-bin(1)"
name: "prezip-bin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prezip-bin/"
description: "prezip-bin – prefix zip delta word list compressor/decompressor"
---

<p>prezip-bin – prefix zip delta word list compressor/decompressor</p> <h2>SYNOPSIS</h2>
<pre><code>prezip-bin [ -V | -d | -z ]</code></pre><h2>DESCRIPTION</h2>
<p><b>prezip-bin</b> compresses/decompresses sorted word lists from standard input to standard output.</p>
<p><i>Prezip-bin</i> is similar to <i><a href="/docs/linux/man/1-word-list-compress/">word-list-compress</a>(1)</i> but it allows a larger character set of {0x00...0x09, 0x0B, 0x0C, 0x0E...0xFF} and multi-words larger than 255 characters in length. It can also decompress <i><a href="/docs/linux/man/1-word-list-compress/">word-list-compress</a>(1)</i> compatible files.</p> <h2>COMMANDS</h2>
<p><i>Prezip-bin</i> accepts only one of these commands.</p>
<dl> 
<dt><b>-V</b></dt> 
<dd>Display <i>prezip-bin</i> version number to standard output.</dd> 
<dt><b>-d</b></dt> 
<dd>Read a compressed word list from standard input and decompress it to standard output. This can be a <i><a href="/docs/linux/man/1-word-list-compress/">word-list-compress</a>(1)</i> or a <i>prezip-bin</i> compressed file.</dd> 
<dt><b>-z</b></dt> 
<dd>Read a binary word list from standard input and compress it to standard output.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>prezip-bin <b>-d</b> &lt;wordlist.cwl &gt;wordlist.txt</dt> 
<dd>Decompress file wordlist.cwl to text file wordlist.txt</dd> 
<dt>prezip-bin <b>-z</b> &lt;wordlist.txt &gt;wordlist.pz 2&gt;errors.txt</dt> 
<dd>Compress wordlist.txt to binary file wordlist.pz and send any error messages to a text file named errors.txt</dd> 
<dt>LC_COLLATE=C sort -u &lt;wordlist.txt <b>|</b> prezip-bin -z &gt;wordlist.pz</dt> 
<dd>Sort a word list, then pipe it to <i>prezip-bin</i> to create a compressed binary wordlist.pz file.</dd> 
<dt>prezip-bin -d &lt;words.pz <b>|</b> aspell create master ./words.rws</dt> 
<dd>Decompress a wordlist, then pipe it to <i><a href="/docs/linux/man/1-aspell/">aspell</a>(1)</i> to create a spelling list. Please check the <i><a href="/docs/linux/man/1-aspell/">aspell</a>(1)</i> info manual for proper usage and options.</dd>
</dl> <h2>TIPS</h2>
<p><i>Prezip-bin</i> is best used with sorted word list type files. It is not a general purpose compression program since resulting files may actually increase in size.</p>
<p>Unlike <i><a href="/docs/linux/man/1-word-list-compress/">word-list-compress</a>(1)</i> if your word list has leading or trailing blank spaces for formatting purposes, you should remove them first before you compress your list using <i>prezip-bin -z</i> , otherwise those spaces will be included in the compressed binary output.</p> <h2>DIAGNOSTICS</h2>
<p><i>Prezip-bin</i> normally exits with a return code of 0. If it encounters an error, a message is sent to standard error output (stderr), and <i>prezip-bin</i> exits with a non-zero return value. Error messages are listed below:</p>
<dl> 
<dt><b>(display help/usage message)</b></dt> 
<dd>Unknown command given on the command line so <i>prezip-bin</i> displays a usage message to standard error output.</dd> 
<dt><b>unknown format</b></dt> 
<dd>The input file appears not to be an expected format, or may possibly be a more advanced format. The output file will be empty.</dd> 
<dt><b>corrupt input</b></dt> 
<dd>This is only for the decompression command <b>-d</b>. The input file appeared to be of a correct format, but something appears wrong now. There may be some valid data in output, but due to input corruption, the rest of the file can not be completed.</dd> 
<dt><b>unexpected EOF</b></dt> 
<dd>The input file appeared okay but ended sooner than expected, therefore the output file is not complete.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aspell/">aspell</a></b>(1), <b><a href="/docs/linux/man/1-aspell-import/">aspell-import</a></b>(1), <b><a href="/docs/linux/man/1-run-with-aspell/">run-with-aspell</a></b>(1), <b><a href="/docs/linux/man/1-word-list-compress/">word-list-compress</a></b>(1)</p>
<p>Aspell is fully documented in its Texinfo manual. See the `<b>aspell</b>' entry in <b>info</b> for more complete documentation.</p> <h2>REPORTING BUGS</h2>
<p>For help, see the Aspell homepage at &lt;http://aspell.net&gt;. Send bug reports/comments to the Aspell user list at the above address.</p> <h2>AUTHOR</h2>
<p>This info page was written by Jose Da Silva &lt;digital@joescat.com&gt;.</p>
