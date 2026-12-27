---
title: "neomutt(1)"
name: "neomutt"
section: "1"
letter: "n"
url: "/docs/linux/man/1-neomutt/"
description: "neomutt – The NeoMutt Mail User Agent (MUA)"
---

<p>neomutt – The NeoMutt Mail User Agent (MUA)</p> <h2>SYNTAX</h2>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-Enx</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] [<b>-H </b><i>draft</i>] [<b>-i </b><i>include</i>] [<b>-b </b><i>address</i>] [<b>-c </b><i>address</i>] [<b>-s </b><i>subject</i>] [<b>-a </b><i>file</i>] ... [<b>--</b>] <i>address</i> ...</td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-nx</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] [<b>-b </b><i>address</i>] [<b>-c </b><i>address</i>] [<b>-s </b><i>subject</i>] [<b>-a </b><i>file</i>] ... [<b>--</b>] <i>address</i> ... <b>&lt; </b><i>message</i></td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-nRy</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] [<b>-f </b><i>mailbox</i>] [<b>-m </b><i>type</i>]</td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] <b>-A </b><i>alias</i></td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] <b>-B</b></td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] <b>-D</b> [<b>-S</b>] [<b>-O</b>]</td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] <b>-d </b><i>level</i> <b>-l </b><i>file</i></td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] <b>-G</b></td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] <b>-g </b><i>server</i></td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] <b>-p</b></td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] <b>-Q </b><i>variable</i> [<b>-O</b>]</td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] <b>-Z</b></td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>config</i>] <b>-z</b> [<b>-f </b><i>mailbox</i>]</td> </tr>
</table>
<table> <tr> <td><code>neomutt</code></td> <td><b>-v</b>[<b>v</b>]</td> </tr>
</table> <h2>DESCRIPTION</h2>
<p>NeoMutt is a small but very powerful text based program for reading and sending electronic mail under Unix operating systems, including support for color terminals, MIME, OpenPGP, and a threaded sorting mode.</p>
<p><b>Note:</b> This manual page gives a brief overview of NeoMutt's command line options. You should find a copy of the full manual in <i>/usr/share/doc/neomutt</i>, in plain text, HTML, and/or PDF format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--</b></dt> 
<dd>Special argument forces NeoMutt to stop option parsing and treat remaining arguments as <i>address</i>es even if they start with a dash</dd> 
<dt><b>-A</b><i> alias</i></dt> 
<dd>Print an expanded version of the given <i>alias</i> to stdout and exit</dd> 
<dt><b>-a</b><i> file</i></dt> 
<dd>Attach one or more <i>file</i>s to a message (must be the last option). Add any addresses after the '<b>--</b>' argument, e.g.:</dd>
<dd> <pre><b>neomutt -a </b><i>image.jpg </i><b>-- </b><i>address1</i>
<b>neomutt -a </b><i>image.jpg *.png </i><b>-- </b><i>address1 address2</i>
    </pre> </dd></dl> <dl> 
<dt><b>-b</b><i> address</i></dt> 
<dd>Specify a blind carbon copy (Bcc) recipient</dd> 
<dt><b>-C</b></dt> 
<dd>Enable cryptographic operations in the cases in which they're disabled by default. Those include:</dd>
</dl> <ul> <li>Batch mode.</li> <li>Sending a postponed message.</li> <li>Resending a message.</li>
</ul> <dl> 
<dt><b>-c</b><i> address</i></dt> 
<dd>Specify a carbon copy (Cc) recipient</dd> 
<dt><b>-D</b></dt> 
<dd>Dump all configuration variables as '<b>name</b>=<b>value</b>' pairs to stdout</dd> 
<dt><b>-D -D</b></dt> 
<dd><b>-DD</b> Like <b>-D</b>, but only show the config that has changed</dd> 
<dt><b>-D -O</b></dt> 
<dd>Like <b>-D</b>, but show one-liner documentation</dd> 
<dt><b>-D -S</b></dt> 
<dd>Like <b>-D</b>, but hide the value of sensitive variables</dd> 
<dt><b>-d</b><i> level</i></dt> 
<dd>Log debugging output to a file (default is &quot;<i>~/.neomuttdebug0</i>&quot;). The <i>level</i> can range from 1–5 and affects verbosity (a value of 2 is recommended)</dd>
<dd>Using this option along with <b>-l</b> is useful to log the early startup process (before reading any configuration and hence $debug_level and $debug_file)</dd></dl>
<dl> 
<dt><b>-E</b></dt> 
<dd>Edit <i>draft</i> (<b>-H</b>) or <i>include</i> (<b>-i</b>) file during message composition</dd> 
<dt><b>-e</b><i> command</i></dt> 
<dd>Specify a <i>command</i> to be run after reading the config files</dd> 
<dt><b>-F</b><i> config</i></dt> 
<dd>Specify an alternative initialization file to read, see <i>FILES</i> section below for a list of regular configuration files</dd> 
<dt><b>-f</b><i> mailbox</i></dt> 
<dd>Specify a <i>mailbox</i> (as defined with <b>mailboxes</b> command) to load</dd> 
<dt><b>-G</b></dt> 
<dd>Start NeoMutt with a listing of subscribed newsgroups</dd> 
<dt><b>-g</b><i> server</i></dt> 
<dd>Like <b>-G</b>, but start at specified news <i>server</i></dd> 
<dt><b>-H</b><i> draft</i></dt> 
<dd>Specify a <i>draft</i> file which contains header and body to use to send a message. If <i>draft</i> is “<b>-</b>”, then data is read from stdin. The draft file is expected to contain just an RFC822 email — headers and a body. Although it is not an mbox file, if an mbox &quot;<b>From </b>&quot; line is present, it will be silently discarded. Draft files are processed the same in interactive and batch mode; they are not passed through untouched. For example, encrypted draft files will be decrypted.</dd> 
<dt><b>-h</b></dt> 
<dd>Print this help message and exit</dd> 
<dt><b>-i</b><i> include</i></dt> 
<dd>Specify an <i>include</i> file to be embedded in the body of a message</dd> 
<dt><b>-l</b><i> file</i></dt> 
<dd>Specify a <i>file</i> for debugging output (default &quot;<i>~/.neomuttdebug0</i>&quot;)</dd>
<dd>This overrules $debug_file setting and NeoMutt keeps up to five debug logs ({ <i>file</i> | $debug_file | <i>~/.neomuttdebug</i> }[<i>0</i>-<i>4</i>]) before override the oldest file</dd></dl>
<dl> 
<dt><b>-m</b><i> type</i></dt> 
<dd>Specify a default mailbox format <i>type</i> for newly created folders</dd>
<dd>The <i>type</i> is either MH, MMDF, Maildir or mbox (case-insensitive)</dd></dl>
<dl> 
<dt><b>-n</b></dt> 
<dd>Do not read the system-wide configuration file</dd> 
<dt><b>-p</b></dt> 
<dd>Resume a prior postponed message, if any</dd> 
<dt><b>-Q</b><i> variable</i></dt> 
<dd>Query a configuration <i>variable</i> and print its value to stdout (after the config has been read and any commands executed). Add -O for one-liner documentation.</dd> 
<dt><b>-R</b></dt> 
<dd>Open mailbox in read-only mode</dd> 
<dt><b>-s</b><i> subject</i></dt> 
<dd>Specify a <i>subject</i> (must be enclosed in quotes if it has spaces)</dd> 
<dt><b>-v</b></dt> 
<dd>Print the NeoMutt version and compile-time definitions and exit</dd> 
<dt><b>-vv</b></dt> 
<dd>Print the NeoMutt license and copyright information and exit</dd> 
<dt><b>-y</b></dt> 
<dd>Start NeoMutt with a listing of all defined mailboxes</dd> 
<dt><b>-Z</b></dt> 
<dd>Open the first mailbox with new message or exit immediately with exit code 1 if none is found in all defined mailboxes</dd> 
<dt><b>-z</b></dt> 
<dd>Open the first or specified (<b>-f</b>) mailbox if it holds any message or exit immediately with exit code 1 otherwise</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><small><b>EDITOR</b></small></dt> 
<dd>Specifies the editor to use if <i>VISUAL</i> is unset. Defaults to the <b>Vi</b> editor if unset.</dd> 
<dt><small><b>EGDSOCKET</b></small></dt> 
<dd>For OpenSSL since version 0.9.5, files, mentioned at <i>RANDFILE</i> below, can be Entropy Gathering Daemon (EGD) sockets. Also, and if exists, <i>~/.entropy</i> and <i>/tmp/entropy</i> will be used to initialize SSL library functions. Specified sockets must be owned by the user and have permission of 600 (octal number representing).</dd> 
<dt><small><b>EMAIL</b></small></dt> 
<dd>The user's email address.</dd> 
<dt><small><b>HOME</b></small></dt> 
<dd>Full path of the user's home directory.</dd> 
<dt><small><b>MAIL</b></small></dt> 
<dd>Full path of the user's spool mailbox.</dd> 
<dt><small><b>MAILCAPS</b></small></dt> 
<dd>Path to search for mailcap files. If unset, a RFC1524 compliant search path that is extended with NeoMutt related paths (at position two and three): &quot;<i>$HOME/.mailcap</i>:<i>/usr/share/neomutt/mailcap</i>:<i>/etc/mailcap</i>:<i>/etc/mailcap</i>:<i>/usr/etc/mailcap</i>:<i>/usr/local/etc/mailcap</i>&quot; will be used instead.</dd> 
<dt><small><b>MAILDIR</b></small></dt> 
<dd>Full path of the user's spool mailbox if <i>MAIL</i> is unset. Commonly used when the spool mailbox is a <b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5) folder.</dd> 
<dt><small><b>MM_NOASK</b></small></dt> 
<dd>If this variable is set, mailcap are always used without prompting first.</dd> 
<dt><small><b>NNTPSERVER</b></small></dt> 
<dd>Similar to configuration variable $news_server, specifies the domain name or address of the default NNTP server to connect. If unset, <i>/etc/nntpserver</i> is used but can be overridden by command line option <b>-g</b>.</dd> 
<dt><small><b>RANDFILE</b></small></dt> 
<dd>Like configuration variable $entropy_file, defines a path to a file which includes random data that is used to initialize SSL library functions. If unset, <i>~/.rnd</i> is used. DO NOT store important data in the specified file.</dd> 
<dt><small><b>REPLYTO</b></small></dt> 
<dd>When set, specifies the default Reply-To address.</dd> 
<dt><small><b>TEXTDOMAINDIR</b></small></dt> 
<dd>Defines an absolute path corresponding to <i>/usr/share/locale</i> that will be recognised by GNU <b><a href="/docs/linux/man/1-gettext/">gettext</a></b>(1) and used for Native Language Support (NLS) if enabled.</dd> 
<dt><small><b>TMPDIR</b></small></dt> 
<dd>Directory in which temporary files are created. Defaults to <i>/tmp</i> if unset. Configuration variable $tmp_dir takes precedence over this one.</dd> 
<dt><small><b>VISUAL</b></small></dt> 
<dd>Specifies the editor to use when composing messages.</dd> 
<dt><small><b>XDG_CONFIG_DIRS</b></small></dt> 
<dd>Specifies a X Desktop Group (XDG) compliant location for the system-wide configuration file, as described in <i>FILES</i> section below. This variable defaults to <i>/etc/xdg</i>. Bypass loading with command line option <b>-n</b>.</dd> 
<dt><small><b>XDG_CONFIG_HOME</b></small></dt> 
<dd>Specifies a XDG compliant location for the user-specific configuration file, as described in <i>FILES</i> section below. This variable defaults to <i>$HOME/.config</i>. Can be overridden by command line option <b>-F</b>.</dd>
</dl> <h2>FILES</h2> <h3>Configuration files</h3>
<p>NeoMutt will read just the first found configuration file of system-wide and user-specific category, from the list below and in that order.</p>
<p>But it allows building of a recursive configuration by using the <b>source</b> command.</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b> #N</b></td> <td style="text-align: center;"><b>system-wide</b></td> <td style="text-align: center;"><b>user-specific</b></td> </tr> <tr> <td style="text-align: right;">1</td> <td><i>$XDG_CONFIG_DIRS/neomutt/neomuttrc</i></td> <td><i>$XDG_CONFIG_HOME/neomutt/neomuttrc</i></td> </tr> <tr> <td style="text-align: right;">2</td> <td><i>$XDG_CONFIG_DIRS/neomutt/Muttrc </i><b>*</b><i></i>)<i></i></td> <td><i>$XDG_CONFIG_HOME/neomutt/muttrc</i></td> </tr> <tr> <td style="text-align: right;">3</td> <td><i>/etc/neomuttrc</i></td> <td><i>$XDG_CONFIG_HOME/mutt/neomuttrc</i></td> </tr> <tr> <td style="text-align: right;">4</td> <td><i>/etc/Muttrc </i><b>*</b><i></i>)<i></i></td> <td><i>$XDG_CONFIG_HOME/mutt/muttrc</i></td> </tr> <tr> <td style="text-align: right;">5</td> <td><i>/usr/share/neomutt/neomuttrc</i></td> <td><i>~/.neomutt/neomuttrc</i></td> </tr> <tr> <td style="text-align: right;">6</td> <td><i>/usr/share/neomutt/Muttrc </i><b>*</b><i></i>)<i></i></td> <td><i>~/.neomutt/muttrc</i></td> </tr> <tr> <td style="text-align: right;">7</td> <td style="text-align: center;">—</td> <td><i>~/.mutt/neomuttrc</i></td> </tr> <tr> <td style="text-align: right;">8</td> <td style="text-align: center;">—</td> <td><i>~/.mutt/muttrc</i></td> </tr> <tr> <td style="text-align: right;">9</td> <td style="text-align: center;">—</td> <td><i>~/.neomuttrc</i></td> </tr> <tr> <td style="text-align: right;">10</td> <td style="text-align: center;">—</td> <td><i>~/.muttrc</i></td> </tr> <tr> <td colspan="3"> <b>*</b>) Note the case of the filename</td> </tr>
</table> <h3>Other relevant files</h3>
<p>Unless otherwise stated, NeoMutt will process all grouped files in the order (from top to bottom) as they are specified in that listing.</p>
<dl> 
<dt><i>~/.mailcap</i></dt> 
 
<dt><i>/etc/mailcap</i></dt> 
<dd>User-specific and system-wide definitions for handling non-text MIME types, look at environment variable <b>MAILCAPS</b> above for additional search locations.</dd> 
<dt><i>~/.neomuttdebug0</i></dt> 
<dd>User's default debug log file. For further details or customising file path see command line options <b>-d</b> and <b>-l</b> above.</dd> 
<dt><i>/etc/mime.types</i></dt> 
 
<dt><i>/etc/mime.types</i></dt> 
 
<dt><i>/usr/share/neomutt/mime.types</i></dt> 
 
<dt><i>~/.mime.types</i></dt> 
<dd>Description files for simple plain text mapping between MIME types and filename extensions. NeoMutt parses these files in the stated order while processing attachments to determine their MIME type.</dd> 
<dt><i>/usr/share/doc/neomutt/manual.</i>{<i>html</i>,<i>pdf</i>,<i>txt</i>}</dt> 
<dd>The full NeoMutt manual in HTML, PDF or plain text format.</dd> 
<dt><i>/tmp/neomutt-</i>XXXX-XXXX-XXXX</dt> 
<dd>Temporary files created by NeoMutt. For custom locations look at description of the environment variable <b>TMPDIR</b> above. Notice that the suffix <i>-XXXX-XXXX-XXXX</i> is just a placeholder for, e.g. hostname, user name/ID, process ID and/or other random data.</dd>
</dl> <h2>BUGS</h2>
<p>See issue tracker at &lt;https://github.com/neomutt/neomutt/issues&gt;.</p> <h2>NO WARRANTIES</h2>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gettext/">gettext</a></b>(1), <b><a href="/docs/linux/man/1-msmtp/">msmtp</a></b>(1), <b>notmuch</b>(1), <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1), <b>smail</b>(1), <b>RAND_egd</b>(3), <b>curses</b>(3), <b>ncurses</b>(3), <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5), <b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5), <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5), <b>neomuttrc</b>(5).</p>
<p>For further NeoMutt information:</p> <dl> 
<dt>• the full manual, see <i>FILES</i> section above</dt> 
 
<dt>• the home page, &lt;https://neomutt.org&gt;</dt> 

</dl> <h2>AUTHOR</h2>
<p>Richard Russon and friends. Use &lt;neomutt-devel@neomutt.org&gt; to contact the developers.</p>
