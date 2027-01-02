---
title: "bogotune-sqlite(1)"
name: "bogotune-sqlite"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bogotune-sqlite/"
description: "bogotune – find optimum parameter settings for bogofilter"
---

<p>bogotune – find optimum parameter settings for bogofilter</p> <h2>SYNOPSIS</h2>
<p>bogotune [-v] [-c config] [-C] [-d dir] [-D] [-r value] [-T value] -n okfile [[-n] okfile [...]] -s spamfile [[-s] spamfile [...]] [-M file]</p><p>bogotune [-h]</p><h2>DESCRIPTION</h2>
<p>Bogotune tries to find optimum parameter settings for bogofilter. It needs at least one set each of spam and non-spam messages. The production wordlist is normally used, but it can be directed to read a different wordlist, or to build its own from half the supplied messages.</p>
<p>In order to produce useful results, bogotune has minimum message count requirements. The wordlist it uses must have at least 2,000 spam and 2,000 non-spam in it and the message files must contain at least 500 spam and 500 non-spam messages. Also, the ratio of spam to non-spam should be in the range 0.2 to 5. If you direct bogotune to build its own wordlist, it will use the half the input or 2000 messages (whichever is larger) for the wordlist.</p>
<p>Message files may be in mbox, maildir, or MH folder or any combination. Msg-count files can also be used, but not mixed with other formats.</p> <h2>OPTIONS</h2>
<p>The <b>-h</b> option prints the help message and exits.</p>
<p>The <b>-v</b> option increases the verbosity level. Level 1 displays the scan output in detail instead of using a progress meter.</p>
<p>The <b>-c</b> <i>filename</i> option tells bogofilter to read the config file named.</p>
<p>The <b>-C</b> option prevents bogotune from reading a configuration file.</p>
<p>The <b>-d</b> <i>dir</i> option specifies the directory for the database. See the ENVIRONMENT section for other directory setting options.</p>
<p>The <b>-D</b> option tells bogotune to build a wordlist in memory using the input messages. The messages are read and divided into two groups. The first group is used to build a wordlist (in ram) and the second is used for tuning. To meet the minimum requirements of 2000 messages in the wordlist and 500 messages for testing, when <b>-D</b> is used, there must be 2500 non-spam and 2500 spam in the input files. If there are enough messages (more than 4000), they will be split evenly between wordlist and testing. Otherwise, they will be split proportionately.</p>
<p>The <b>-n</b> option tells bogotune that the following argument is a file (or folder) containing non-spam. Since version 1.0.3, multiple arguments to the <b>-n</b> option can be given. All non-option arguments until the next <b>-s</b> option will be treated as though they had been preceded by <b>-n</b></p>
<p>The <b>-s</b> option tells bogotune that the following argument is a file (or folder) containing spam. It can be repeated as often as necessary. Since version 1.0.3, multiple arguments to the <b>-s</b> can be given. All non-option arguments until the next <b>-n</b> option will be treated as though they had been preceded by <b>-s</b>.</p>
<p>The <b>-r </b><b></b><i>value</i> option tells bogotune to use the following parameter as the robx value.</p>
<p>The <b>-T </b><b></b><i>value</i> option tells bogotune to use the following parameter as fp target value.</p>
<p>The <b>-M </b><b></b><i>file</i> option tells bogotune to convert the file to message count format. This format provides a sorted list of each message's unique tokens, along with their ham and spam counts. Sorting hides the sense of the messages quite effectively, thus protecting privacy. The message-count format allows bogotune and bogofilter to score messages quickly without needing the original token database.</p> <h2>ENVIRONMENT</h2>
<p>Bogofilter uses a database directory, which can be set in the config file. If not set there, bogofilter will use the value of <b>BOGOFILTER_DIR</b>. Both can be overridden by the <b>-d</b><b></b><i>dir</i> option. If none of that is available, bogofilter will use directory $HOME/.bogofilter.</p> <h2>BUGS</h2>
<p>Bogotune is not particularly robust when presented with garbage input.</p> <h2>AUTHOR</h2>
<p>The bogofilter developer team.</p>
<p>For updates, see <b>the bogofilter project page</b>[1].</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-bogofilter/">bogofilter</a>(1), <a href="/docs/linux/man/1-bogolexer/">bogolexer</a>(1), <a href="/docs/linux/man/1-bogoupgrade/">bogoupgrade</a>(1), <a href="/docs/linux/man/1-bogoutil/">bogoutil</a>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>the bogofilter project page</dd>
</dl>
<p>http://bogofilter.sourceforge.net/</p>
