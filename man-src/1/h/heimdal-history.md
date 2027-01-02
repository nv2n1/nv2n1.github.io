---
title: "heimdal-history(1)"
name: "heimdal-history"
section: "1"
letter: "h"
url: "/docs/linux/man/1-heimdal-history/"
description: "heimdal-history – Password history via Heimdal external strength checking"
---

<p>heimdal-history – Password history via Heimdal external strength checking</p> <h2>SYNOPSIS</h2>
<pre><code>heimdal-history [-chmq] [-b target-time] [-d database]
[-S length-stats-db] [-s strength-program] [principal]</code></pre><h2>DESCRIPTION</h2>
<p><b>heimdal-history</b> is an implementation of password history via the Heimdal external password strength checking interface. It stores separate history for each principal, hashed using Crypt::PBKDF2 with randomly-generated salt. (The randomness is from a weak pseudorandom number generator, not strongly random.) Password history is stored indefinitely (implementing infinite history); older password hashes are never removed by this program.</p>
<p>Password history is stored in a BerkeleyDB DB_HASH file. The key is the principal. The value is a JSON array of objects, each of which has two keys. &quot;timestamp&quot; contains the time when the history entry was added (in POSIX seconds since UNIX epoch), and &quot;hash&quot; contains the hash of a previously-used password in the Crypt::PBKDF2 LDAP-compatible format. Passwords are hashed using PBKDF2 (from PKCS#5) with SHA-256 as the underlying hash function using a number of rounds configured in this script. See Crypt::PBKDF2 for more information.</p>
<p><b>heimdal-history</b> also checks password strength before checking history. It does so by invoking another program that also uses the Heimdal external password strength checking interface. By default, it runs <b>/usr/bin/heimdal-strength</b>. Only if that program approves the password does it hash it and check history.</p>
<p>For more information on how to set up password history, see &quot;CONFIGURATION&quot; below.</p>
<p>As with any implementation of the Heimdal external password strength checking protocol, <b>heimdal-history</b> expects, on standard input:</p>

<pre>    principal: &lt;principal&gt;
    new-password: &lt;password&gt;
    end
</pre>
<p>(with no leading whitespace). &lt;principal&gt; is the principal changing its password (passed to the other password strength checking program but otherwise unused here), and &lt;password&gt; is the new password. There must be exactly one space after the colon. Any subsequent spaces are taken to be part of the principal or password.</p>
<p>If the password is accepted, <b>heimdal-history</b> will assume that it will be used and will update the history database to record the new password. It will also update the password length statistics database to account for the new password.</p>
<p>If invoked as root, <b>heimdal-history</b> will run the external strength checking program as user &quot;nobody&quot; and group &quot;nogroup&quot;, and will check and write to the history database as user &quot;_history&quot; and group &quot;_history&quot;. These users must exist on the system if it is run as root.</p>
<p>The result of each password check will be logged to syslog (priority LOG_INFO, facility LOG_AUTH). Each log line will be a set of key/value pairs in the format &quot;<i>key</i>=<i>value</i>&quot;. The keys are:</p>
<dl> 
<dt>action</dt> 
<dd>The action performed (currently always &quot;check&quot;).</dd> 
<dt>principal</dt> 
<dd>The principal for which a password was checked.</dd> 
<dt>error</dt> 
<dd>An internal error message that did not stop the history check, but which may indicate that something is wrong with the history database (such as corrupted entries or invalid hashes). If this key is present, neither &quot;result&quot; nor &quot;reason&quot; will be present. There will be a subsequent log message from the same invocation giving the final result of the history check (assuming <b>heimdal-history</b> doesn't exit with a fatal error).</dd> 
<dt>result</dt> 
<dd>Either &quot;accepted&quot; or &quot;rejected&quot;.</dd> 
<dt>reason</dt> 
<dd>If the password was rejected, the reason for the rejection.</dd>
</dl>
<p>The value will be surrounded with double quotes if it contains a double quote or space. Any double quotes in the value will be doubled, so &quot;&quot;&quot; becomes &quot;&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <i>target-time</i>, <b>--benchmark</b>=<i>target-time</i></dt> 
<dd>Do not do a password history check. Instead, benchmark the hash algorithm with various possible iteration counts and find an iteration count that results in <i>target-time</i> seconds of computation time required to hash a password (which should be a real number). A result will be considered acceptable if it is within 0.005 seconds of the target time. The results will be printed to standard output and then <b>heimdal-history</b> will exit successfully.</dd> 
<dt><b>-c</b>, <b>--check-only</b></dt> 
<dd>Check password history and password strength and print the results as normal, but do not update the history or length statistics databases. This is a read-only mode of operation that will not make any changes to the underlying database, only report if a password would currently be accepted.</dd> 
<dt><b>-d</b> <i>database</i>, <b>--database</b>=<i>database</i></dt> 
<dd>Use <i>database</i> as the history database file instead of the default (<i>/var/lib/heimdal-history/history.db</i>). Primarily used for testing, since Heimdal won't pass this argument.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short usage message and exit.</dd> 
<dt><b>-m</b>, <b>--manual</b>, <b>--man</b></dt> 
<dd>Display this manual and exit.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress logging to syslog and only return the results on standard output and standard error. Primarily used for testing, since Heimdal won't pass this argument.</dd> 
<dt><b>-S</b> <i>length-stats-db</i>, <b>--stats</b>=<i>length-stats-db</i></dt> 
<dd>Use <i>length-stats-db</i> as the database file for password length statistics instead of the default (<i>/var/lib/heimdal-history/lengths.db</i>). Primarily used for testing, since Heimdal won't pass this argument.</dd> 
<dt><b>-s</b> <i>strength-program</i>, <b>--strength</b>=<i>strength-program</i></dt> 
<dd>Run <i>strength-program</i> as the external strength-checking program instead of the default (<i>/usr/bin/heimdal-strength</i>). Primarily used for testing, since Heimdal won't pass this argument.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Additional setup is required to use this history implementation with your Heimdal KDC.</p>
<p>First, ensure that its dependencies are installed, and then examine the local configuration settings at the top of the <b>heimdal-history</b> program. By default, it requires a &quot;_history&quot; user and &quot;_history&quot; group be present on the system, and all history information will be read and written as that user and group. It also requires a &quot;nobody&quot; user and &quot;nogroup&quot; group to be present (this should be the default with most variants of UNIX), and all strength checking will be done as that user and group. It uses various files in <i>/var/lib/heimdal-history</i> to store history and statistical information by default, so if using the defaults, create that directory and ensure it is writable by the &quot;_history&quot; user.</p>
<p>Once that setup is done, change your &quot;[password_quality]&quot; configuration in <i>krb5.conf</i> or <i>kdc.conf</i> to:</p>

<pre>    [password_quality]
        policies         = external-check
        external_program = /usr/local/bin/heimdal-history
</pre>
<p>The <b>heimdal-history</b> program will automatically also run <b>heimdal-strength</b> as well, looking for it in <i>/usr/bin</i>. Change the $STRENGTH_PROGRAM setting at the top of the script if you have that program in a different location. You should continue to configure <b>heimdal-strength</b> as if you were running it directly.</p> <h2>RETURN STATUS</h2>
<p>On approval of the password, <b>heimdal-history</b> will print &quot;APPROVED&quot; and a newline to standard output and exit with status 0.</p>
<p>If the password is rejected by the strength checking program or if it (or a version with a single character removed) matches one of the hashes stored in the password history, <b>heimdal-history</b> will print the reason for rejection to standard error and exit with status 0.</p>
<p>On any internal error, <b>heimdal-history</b> will print the error to standard error and exit with a non-zero status.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/bin/heimdal-strength</i></dt> 
<dd>The default password strength checking program. This program must follow the Heimdal external password strength checking API.</dd> 
<dt><i>/var/lib/heimdal-history/history.db</i></dt> 
<dd>The default database path. If <b>heimdal-strength</b> is run as root, this file needs to be readable and writable by user &quot;_history&quot; and group &quot;_history&quot;. If it doesn't exist, it will be created with mode 0600.</dd> 
<dt><i>/var/lib/heimdal-history/history.db.lock</i></dt> 
<dd>The lock file used to synchronize access to the history database. As with the history database, if <b>heimdal-strength</b> is run as root, this file needs to be readable and writable by user &quot;_history&quot; and group &quot;_history&quot;.</dd> 
<dt><i>/var/lib/heimdal-history/lengths.db</i></dt> 
<dd>The default length statistics path, which will be a BerkeleyDB DB_HASH file of password lengths to counts of passwords with that length. If <b>heimdal-strength</b> is run as root, this file needs to be readable and writable by user &quot;_history&quot; and group &quot;_history&quot;. If it doesn't exist, it will be created with mode 0600.</dd> 
<dt><i>/var/lib/heimdal-history/lengths.db.lock</i></dt> 
<dd>The lock file used to synchronize access to the length statistics database. As with the length statistics database, if <b>heimdal-strength</b> is run as root, this file needs to be readable and writable by user &quot;_history&quot; and group &quot;_history&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2016-2017, 2020, 2023 Russ Allbery &lt;eagle@eyrie.org&gt;</p>
<p>Copyright 2013-2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
<p>SPDX-License-Identifier: MIT</p> <h2>SEE ALSO</h2>
<p>Crypt::PBKDF2, <b>heimdal-strength</b>(1)</p>
