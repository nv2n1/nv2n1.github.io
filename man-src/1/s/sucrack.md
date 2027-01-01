---

title: "sucrack(1)"
name: "sucrack"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sucrack/"
description: "sucrack – is a multithreaded Linux/UNIX tool for brute-force cracking of local user accounts via su."
---

<p><b>sucrack - is a multithreaded Linux/UNIX tool for brute-force cracking of local user accounts via su.</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>sucrack [options] wordlist</code></pre><h2>DESCRIPTION</h2>
<p><b>sucrack</b> is a multithreaded Linux/UNIX tool brute-force cracking tool that drives <a href="/docs/linux/man/1-su/">su</a>(1) with referencing a specific user and uses words from a wordlist as passwords. Running <b>sucrack</b> does not require high privileges on the target system.</p>
 <h2>OPTIONS</h2>
<p><b>sucrack</b> allows reading passwords from stdin. In that case, use '-' instead of a filename as wordlist parameter.</p>
<dl> 
<dt><b>Common options:</b></dt> 
 
<dt><i>-h</i></dt> 
<dd>print help message</dd> 
<dt><i>-a</i></dt> 
<dd>use ansi escape codes for nice looking statistics (requires --enable-statistics configuration flag)</dd> 
<dt><i>-s &lt;seconds&gt;</i></dt> 
<dd>statistics display intervall (requires --enable-statistics configuration flag)</dd> 
<dt><i>-c</i></dt> 
<dd>only print statistics if a key other than `q' is pressed</dd> 
<dt><i>-r</i></dt> 
<dd>enable rewriting of dictionary words (see rules below)</dd> 
<dt><i>-w &lt;num&gt;</i></dt> 
<dd>number of threads to run with.</dd> 
<dt><i>-b &lt;size&gt;</i></dt> 
<dd>size of the word list buffer</dd> 
<dt><i>-u &lt;user&gt;</i></dt> 
<dd>user account to su to</dd> 
<dt><i>-l &lt;rules&gt;</i></dt> 
<dd>specify certain rules for the rewriting process</dd> 
<dt><b>Rewriting rules:</b></dt> 
 
<dt><i>A</i></dt> 
<dd>Rewrite word with only upper case characters</dd> 
<dt><i>F</i></dt> 
<dd>Rewrite word with first character as upper case</dd> 
<dt><i>L</i></dt> 
<dd>Rewrite word with last character as upper case</dd> 
<dt><i>a</i></dt> 
<dd>Rewrite word with only lower case characters</dd> 
<dt><i>f</i></dt> 
<dd>Rewrite word with first character as lower case</dd> 
<dt><i>l</i></dt> 
<dd>Rewrite word with last character as lower case</dd> 
<dt><i>D</i></dt> 
<dd>Prepend each digit (0-9) to the word</dd> 
<dt><i>d</i></dt> 
<dd>Append each digit (0-9) to the word</dd> 
<dt><i>e</i></dt> 
<dd>enleet the word</dd> 
<dt><i>x</i></dt> 
<dd>apply all rules to a word  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><i>SUCRACK_SU_PATH</i></dt> 
<dd>The path to su (usually /bin/su or /usr/bin/su)</dd> 
<dt><i>SUCRACK_AUTH_FAILURE</i></dt> 
<dd>The message su returns on an authentication failure (like &quot;su: Authentication failure&quot; or &quot;su: Sorry&quot;)</dd> 
<dt><i>SUCRACK_AUTH_SUCCESS</i></dt> 
<dd>The message that indicates an authentication success. This message must not be a password listed in the wordlist (default is &quot;SUCRACK_SUCCESS&quot;)  </dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Nico Leidecker &lt;nfl@portcullis-security.com&gt;</dt> 
<dd>http://www.leidecker.info  </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-su/">su</a>(1)</b></dt> 

</dl>
