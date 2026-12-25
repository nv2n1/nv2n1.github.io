---

title: "mutt(1)"
name: "mutt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mutt/"
description: "mutt – The Mutt Mail User Agent"
---

<p>mutt – The Mutt Mail User Agent</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>mutt</b></dt> 
<dd>[<b>-nRyzZ</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>rcfile</i>] [<b>-m </b><i>type</i>] [<b>-f </b><i>mailbox</i>]</dd> 
<dt><b>mutt</b></dt> 
<dd>[<b>-Enx</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>rcfile</i>] [<b>-H </b><i>draft</i>] [<b>-i </b><i>include</i>] <br/> [<b>-b </b><i>bcc-addr</i>] [<b>-c </b><i>cc-addr</i>] [<b>-s </b><i>subject</i>] <br/> [<b>-a </b><i>file ... </i><b>--</b>] <i>to-addr ...</i></dd> 
<dt><b>mutt</b></dt> 
<dd>[<b>-nx</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>rcfile</i>] [<b>-b </b><i>bcc-addr</i>] [<b>-c </b><i>cc-addr</i>] <br/> [<b>-s </b><i>subject</i>] [<b>-a </b><i>file ... </i><b>--</b>] <i>to-addr ... </i>&lt; message</dd> 
<dt><b>mutt</b></dt> 
<dd>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>rcfile</i>] <b>-p</b></dd> 
<dt><b>mutt</b></dt> 
<dd>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>rcfile</i>] <b>-A </b><i>alias</i></dd> 
<dt><b>mutt</b></dt> 
<dd>[<b>-n</b>] [<b>-e </b><i>command</i>] [<b>-F </b><i>rcfile</i>] <b>-Q </b><i>variable</i></dd> 
<dt><b>mutt</b></dt> 
<dd><b>-v</b>[<b>v</b>]</dd> 
<dt><b>mutt</b></dt> 
<dd><b>-D</b></dd>
</dl><h2>DESCRIPTION</h2>
<p>Mutt is a small but very powerful text based program for reading and sending electronic mail under unix operating systems, including support for color terminals, MIME, OpenPGP, and a threaded sorting mode.</p>
<p><b>Note</b>: This manual page gives a brief overview of the <b>mutt</b> executable command line options. A copy of the full manual is located in <i>/usr/share/doc/mutt</i>, in text, HTML, and/or PDF format. Please refer to the manual to learn how to use and configure Mutt.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b><i> alias</i></dt> 
<dd>Print an expanded version of the given <i>alias</i> and exit.</dd> 
<dt><b>-a</b><i> file ... </i></dt> 
<dd>Attach a <i>file</i> using MIME. Separating <i>file</i> and <i>to-addr</i> arguments with “<b>--</b>” is mandatory. For example:  <pre>mutt -a image.jpg -- to-addr
mutt -a img.jpg *.png -- to-addr-1 to-addr-2</pre> <p>The <b>-a</b> option must be placed at the end of command line options.</p> </dd> 
<dt><b>-b</b><i> bcc-addr</i></dt> 
<dd>Specify a blind carbon copy (BCC) address.</dd> 
<dt><b>-c</b><i> cc-addr</i></dt> 
<dd>Specify a carbon copy (CC) address.</dd> 
<dt><b>-d</b><i> level</i></dt> 
<dd>If Mutt was compiled with <b>+DEBUG</b> log debugging output to <i>~/.muttdebug0</i>. <i>Level</i> can range from -5 to 5 and affects verbosity. A value of zero disables debugging. A value less than zero disables automatic log file rotation; the log level is then its absolute value. A value of 2 (-2) is recommended for most diagnosis.</dd> 
<dt><b>-D</b></dt> 
<dd>Print the value of all configuration options to stdout.</dd> 
<dt><b>-E</b></dt> 
<dd>Edit the <i>draft</i> file specified by <b>-H</b> or <i>include</i> file specified by <b>-i</b> during message composition.</dd> 
<dt><b>-e</b><i> command</i></dt> 
<dd>Specify a configuration <i>command</i> to be run after processing of initialization files.</dd> 
<dt><b>-f</b><i> mailbox</i></dt> 
<dd>Specify a <i>mailbox</i> to load.</dd> 
<dt><b>-F</b><i> rcfile</i></dt> 
<dd>Use <i>rcfile</i> instead of the user configuration file.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a short option summary and exit.</dd> 
<dt><b>-H</b><i> draft</i></dt> 
<dd>Specify a <i>draft</i> file which contains header and body to use to send a message. If <i>draft</i> is “<b>-</b>”, then data is read from stdin. The draft file is expected to contain just an RFC822 email — headers and a body. Although it is not an mbox file, if an mbox &quot;<b>From </b>&quot; line is present, it will be silently discarded. Draft files are processed the same in interactive and batch mode; they are not passed through untouched. For example, encrypted draft files will be decrypted.</dd> 
<dt><b>-i</b><i> include</i></dt> 
<dd>Specify an <i>include</i> file to be inserted into the body of a message. Ignored if <b>-H</b> is set. If <i>include</i> is “<b>-</b>”, then data is read from stdin.</dd> 
<dt><b>-m</b><i> type</i></dt> 
<dd>Specify a default mailbox <i>type</i> for newly created folders. Can be one of the following: mbox, MMDF, MH or Maildir. See also <b>$mbox_type</b> in the manual.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not read the system-wide Muttrc configuration file.</dd> 
<dt><b>-p</b></dt> 
<dd>Resume a postponed message. Exit immediately if there are no postponed messages.</dd> 
<dt><b>-Q</b><i> variable</i></dt> 
<dd>Query a configuration <i>variable</i>. The query is performed after all configuration files have been parsed, and any <i>commands</i> given on the command line have been executed.</dd> 
<dt><b>-R</b></dt> 
<dd>Open a mailbox in read-only mode.</dd> 
<dt><b>-s</b><i> subject</i></dt> 
<dd>Specify the <i>subject</i> of the message. Must be enclosed in quotes if it contains spaces.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the Mutt version number and compile-time definitions.</dd> 
<dt><b>-vv</b></dt> 
<dd>Display license and copyright information.</dd> 
<dt><b>-x</b></dt> 
<dd>Emulate the <b><a href="/docs/linux/man/1-mailx/">mailx</a></b>(1) compose mode.</dd> 
<dt><b>-y</b></dt> 
<dd>Start Mutt with a listing of all mailboxes specified by the <i>mailboxes</i> configuration command.</dd> 
<dt><b>-z</b></dt> 
<dd>Exit immediately with code 1 if <i>mailbox</i> specified by <b>-f</b> does not contain any messages.</dd> 
<dt><b>-Z</b></dt> 
<dd>Open the first mailbox specified by the <i>mailboxes</i> configuration command which contains new mail. Exit immediately with code 1 if there is no new mail in any of them.</dd> 
<dt><b>--</b></dt> 
<dd>Treat remaining arguments as <i>to-addr</i> even if they start with a dash. See also <b>-a</b> above. <i>To-addr</i> can be a local or network mail address as well as mailto: URL.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>EDITOR, VISUAL</dt> 
<dd>Specifies the editor to use when composing messages. If both EDITOR and VISUAL are set, VISUAL takes precedence. If neither EDITOR nor VISUAL are set, the default is <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1).</dd> 
<dt>EGDSOCKET, RANDFILE</dt> 
<dd>Paths used to initialize the random engine for SSL library.</dd> 
<dt>EMAIL</dt> 
<dd>The user's e-mail address.</dd> 
<dt>HOME</dt> 
<dd>Full path of the user's home directory.</dd> 
<dt>MAIL</dt> 
<dd>Full path of the user's spool mailbox.</dd> 
<dt>MAILDIR</dt> 
<dd>Full path of the user's spool mailbox if MAIL is unset. Commonly used when the spool mailbox is a <b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5) folder.</dd> 
<dt>MAILCAPS</dt> 
<dd>Path to search for mailcap files.</dd> 
<dt>MM_NOASK</dt> 
<dd>If this variable is set, mailcap are always used without prompting first.</dd> 
<dt>PGPPATH</dt> 
<dd>Directory in which the user's PGP public keyring can be found. When used with the original PGP program, mutt and <b>mutt_pgpring</b>(1) rely on this being set.</dd> 
<dt>REPLYTO</dt> 
<dd>Default Reply-To address.</dd> 
<dt>TMPDIR</dt> 
<dd>Directory in which temporary files are created. If unset, <i>/tmp</i> is used for $tmpdir, and <i>/var/tmp</i> is used for $tmpdraftdir. See also the $tmpdir and $tmpdraftdir configuration variables.</dd> 
<dt>LC_ALL, LC_CTYPE, LANG</dt> 
<dd>Used to determine charset and locale to use.</dd> 
<dt>TEXTDOMAINDIR</dt> 
<dd>Directory containing translation files. If set, this path overwrite the Mutt installation directory. Used for testing translation changes.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.muttrc</i></dt> 
 
<dt><i>~/.mutt/muttrc</i></dt> 
 
<dt><i>$XDG_CONFIG_HOME/mutt/muttrc</i></dt> 
<dd>User configuration files.</dd> 
<dt><i>/etc/Muttrc or /usr/share/mutt/Muttrc</i></dt> 
<dd>System-wide configuration file.</dd> 
<dt><i>/tmp/muttXXXXXX</i></dt> 
<dd>Temporary files created by Mutt.</dd> 
<dt><i>~/.muttdebug0</i></dt> 
<dd>File containing debugging output. Log files are automatically rotated by <b>mutt</b> changing the number at the end. See <b>-d</b> option above.</dd> 
<dt><i>~/.mailcap</i></dt> 
<dd>User definition for handling non-text MIME types.</dd> 
<dt><i>/etc/mailcap</i></dt> 
<dd>System definition for handling non-text MIME types.</dd> 
<dt><i>~/.mime.types</i></dt> 
<dd>User's personal mapping between MIME types and file extensions.</dd> 
<dt><i>/etc/mime.types</i></dt> 
<dd>System mapping between MIME types and file extensions.</dd> 
<dt><i>/usr/bin/mutt_dotlock</i></dt> 
<dd>The privileged dotlocking program.</dd> 
<dt><i>/usr/share/doc/mutt/manual.txt.gz</i></dt> 
<dd>The Mutt manual.</dd>
</dl> <h2>BUGS</h2>
<p>None. Mutts have fleas, not bugs.</p> <h2>FLEAS</h2>
<p>Suspend/resume while editing a file with an external editor does not work under SunOS 4.x if you use the curses lib in /usr/5lib. It <i>does</i> work with the S-Lang library, however.</p>
<p>Resizing the screen while using an external pager causes Mutt to go haywire on some systems.</p>
<p>Suspend/resume does not work under Ultrix.</p>
<p>The help line for the index menu is not updated if you change the bindings for one of the functions listed while Mutt is running.</p>
<p>For a more up-to-date list of bugs, errm, fleas, please visit the mutt project's bug tracking system under https://gitlab.com/muttmua/mutt/issues. NOTE: The bug tracking system is not meant for feature requests. These should go to the mutt-dev mailing list, see section 1.2 Mailing Lists of the manual for details.</p> <h2>NO WARRANTIES</h2>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mutt_dotlock/">mutt_dotlock</a></b>(1), <b>mutt_pgpring</b>(1), <b><a href="/docs/linux/man/1-pgpewrap/">pgpewrap</a></b>(1), <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1), <b>smail</b>(1), <b><a href="/docs/linux/man/1-smime_keys/">smime_keys</a></b>(1), <b>curses</b>(3), <b>ncurses</b>(3), <b><a href="/docs/linux/man/5-mailcap/">mailcap</a></b>(5), <b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5), <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5), <b><a href="/docs/linux/man/5-mmdf/">mmdf</a></b>(5), <b><a href="/docs/linux/man/5-muttrc/">muttrc</a></b>(5)</p>
<p>Mutt Home Page: http://www.mutt.org/</p>
<p>The Mutt manual</p>
<p>RFC5322 — Internet Message Format: https://tools.ietf.org/rfcmarkup/5322 (obsoletes RFC2822 and RFC822)</p> <h2>AUTHOR</h2>
<p>Michael Elkins, and others. Use &lt;mutt-dev@mutt.org&gt; to contact the developers.</p>
