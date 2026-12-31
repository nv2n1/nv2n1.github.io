---

title: "pdbtool(1)"
name: "pdbtool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdbtool/"
description: "pdbtool – An application to test and convert syslog-ng pattern database rules"
---

<p>pdbtool – An application to test and convert syslog-ng pattern database rules</p> <h2>SYNOPSIS</h2>
<pre><code>pdbtool [command] [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page is only an abstract, for the complete documentation of syslog-ng and pdbtool, see <b></b><b>The syslog-ng Administrator Guide</b>[1].</p>
<p>The syslog-ng application can match the contents of the log messages to a database of predefined message patterns (also called patterndb). By comparing the messages to the known patterns, syslog-ng is able to identify the exact type of the messages, tag the messages, and sort them into message classes. The message classes can be used to classify the type of the event described in the log message. The functionality of the pattern database is similar to that of the logcheck project, but the syslog-ng approach is faster, scales better, and is much easier to maintain compared to the regular expressions of logcheck.</p>
<p>The <b>pdbtool</b> application is a utility that can be used to:</p>

<p>•test messages, or specific rules</p>

<p>•convert an older pattern database to the latest database format</p>

<p>•merge pattern databases into a single file</p>

<p>•automatically create pattern databases from a large amount of log messages</p>

<p>•dump the RADIX tree built from the pattern database (or a part of it) to explore how the pattern matching works.</p> <h2>THE DICTIONARY COMMAND</h2>
<p><b>dictionary</b> [options]</p>
<p>Lists every name-value pair that can be set by the rules of the pattern database.</p>
<p><b>--dump-tags</b> or <b>-T</b></p>
<p>List the tags instead of the names of the name-value pairs.</p>
<p><b>--pdb &lt;path-to-file&gt;</b> or <b>-p &lt;path-to-file&gt;</b></p>
<p>Name of the pattern database file to use.</p>
<p><b>--program &lt;programname&gt;</b> or <b>-P &lt;programname&gt;</b></p>
<p>List only the name-value pairs that can be set for the messages of the specified <i>$PROGRAM</i> application.</p> <h2>THE DUMP COMMAND</h2>
<p><b>dump</b> [options]</p>
<p>Display the RADIX tree built from the patterns. This shows how are the patterns represented in syslog-ng and it might also help to track down pattern-matching problems. The dump utility can dump the tree used for matching the PROGRAM or the MESSAGE parts.</p>
<p><b>--debug</b> or <b>-d</b></p>
<p>Enable debug/diagnostic messages on stderr.</p>
<p><b>--pdb</b> or <b>-p</b></p>
<p>Name of the pattern database file to use.</p>
<p><b>--program</b> or <b>-P</b></p>
<p>Displays the RADIX tree built from the patterns belonging to the <i>${PROGRAM}</i> application.</p>
<p><b>--program-tree</b> or <b>-T</b></p>
<p>Display the <i>${PROGRAM}</i> tree.</p>
<p><b>--verbose</b> or <b>-v</b></p>
<p>Enable verbose messages on stderr.</p>
<p>Example and sample output:</p>
 <pre>pdbtool dump -p patterndb.xml  -P 'sshd'</pre>  <pre>'p'
   'assword for'
     @QSTRING:@
       'from'
        @QSTRING:@
          'port '
            @NUMBER:@ rule_id='fc49054e-75fd-11dd-9bba-001e6806451b'
              ' ssh' rule_id='fc55cf86-75fd-11dd-9bba-001e6806451b'
                 '2' rule_id='fc4b7982-75fd-11dd-9bba-001e6806451b'
    'ublickey for'
      @QSTRING:@
        'from'
         @QSTRING:@
           'port '
             @NUMBER:@ rule_id='fc4d377c-75fd-11dd-9bba-001e6806451b'
               ' ssh' rule_id='fc5441ac-75fd-11dd-9bba-001e6806451b'
                  '2' rule_id='fc44a9fe-75fd-11dd-9bba-001e6806451b'
              </pre> <h2>THE MATCH COMMAND</h2>
<p><b>match</b> [options]</p>
<p>Use the <b>match</b> command to test the rules in a pattern database. The command tries to match the specified message against the patterns of the database, evaluates the parsers of the pattern, and also displays which part of the message was parsed successfully. The command returns with a <i>0</i> (success) or <i>1</i> (no match) return code and displays the following information:</p>

<p>•the class assigned to the message (that is, system, violation, and so on),</p>

<p>•the ID of the rule that matched the message, and</p>

<p>•the values of the parsers (if there were parsers in the matching pattern).</p>
<p>The <b>match</b> command has the following options:</p>
<p><b>--color-out </b> or <b>-c</b></p>
<p>Color the terminal output to highlight the part of the message that was successfully parsed.</p>
<p><b>--debug</b> or <b>-d</b></p>
<p>Enable debug/diagnostic messages on stderr.</p>
<p><b>--debug-csv</b> or <b>-C</b></p>
<p>Print the debugging information returned by the <i>--debug-pattern</i> option as comma-separated values.</p>
<p><b>--debug-pattern</b> or <b>-D</b></p>
<p>Print debugging information about the pattern matching. See also the <i>--debug-csv</i> option.</p>
<p><b>--file=&lt;filename-with-path&gt;</b> or <b>-f</b></p>
<p>Process the messages of the specified log file with the pattern database. This option allows one to classify messages offline, and to apply the pattern database to already existing logfiles. To read the messages from the standard input (stdin), specify a hyphen (<i>-</i>) character instead of a filename.</p>
<p><b>--filter=&lt;filter-expression&gt;</b> or <b>-F</b></p>
<p>Print only messages matching the specified syslog-ng filter expression.</p>
<p><b>--message</b> or <b>-M</b></p>
<p>The text of the log message to match (only the <i>${MESSAGE}</i> part without the syslog headers).</p>
<p><b>--pdb</b> or <b>-p</b></p>
<p>Name of the pattern database file to use.</p>
<p><b>--program</b> or <b>-P</b></p>
<p>Name of the program to use, as contained in the <i>${PROGRAM}</i> part of the syslog message.</p>
<p><b>--template=&lt;template-expression&gt;</b> or <b>-T</b></p>
<p>A syslog-ng template expression that is used to format the output messages.</p>
<p><b>--verbose</b> or <b>-v</b></p>
<p>Enable verbose messages on stderr.</p>
<p>Example: The following command checks if the patterndb.xml file recognizes the <i>Accepted publickey for myuser from 127.0.0.1 port 59357 ssh2</i> message:</p>
 <pre>pdbtool match -p patterndb.xml -P sshd -M &quot;Accepted publickey for myuser from 127.0.0.1 port 59357 ssh2&quot;</pre> <p>The following example applies the sshd.pdb pattern database file to the log messages stored in the /var/log/messages file, and displays only the messages that received a <i>useracct</i> tag.</p>
 <pre>pdbtool match -p sshd.pdb \
  –file /var/log/messages \
  –filter ‘tags(“usracct”);’ </pre> <h2>THE MERGE COMMAND</h2>
<p><b>merge</b> [options]</p>
<p>Use the <b>merge</b> command to combine separate pattern database files into a single file (pattern databases are usually stored in separate files per applications to simplify maintenance). If a file uses an older database format, it is automatically updated to the latest format (V3). See the <b></b><b>The syslog-ng Administrator Guide</b>[1] for details on the different pattern database versions.</p>
<p><b>--debug</b> or <b>-d</b></p>
<p>Enable debug/diagnostic messages on stderr.</p>
<p><b>--directory</b> or <b>-D</b></p>
<p>The directory that contains the pattern database XML files to be merged.</p>
<p><b>--glob</b> or <b>-G</b></p>
<p>Specify filenames to be merged using a glob pattern, for example, using wildcards. For details on glob patterns, see <b>man glob</b>. This pattern is applied only to the filenames, and not on directory names.</p>
<p><b>--pdb</b> or <b>-p</b></p>
<p>Name of the output pattern database file.</p>
<p><b>--recursive</b> or <b>-r</b></p>
<p>Merge files from subdirectories as well.</p>
<p><b>--verbose</b> or <b>-v</b></p>
<p>Enable verbose messages on stderr.</p>
<p>Example:</p>
 <pre>pdbtool merge --recursive --directory /home/me/mypatterns/  --pdb /var/lib/syslog-ng/patterndb.xml</pre> <p>Currently it is not possible to convert a file without merging, so if you only want to convert an older pattern database file to the latest format, you have to copy it into an empty directory.</p> <h2>THE PATTERNIZE COMMAND</h2>
<p><b>patternize</b> [options]</p>
<p>Automatically create a pattern database from a log file containing a large number of log messages. The resulting pattern database is printed to the standard output (stdout). The <b>pdbtool patternize</b> command uses a data clustering technique to find similar log messages and replacing the differing parts with <i>@ESTRING:: @</i> parsers. For details on pattern databases and message parsers, see the <b></b><b>The syslog-ng Administrator Guide</b>[1]. The <b>patternize</b> command is available only in version 3.2 and later.</p>
<p><b>--debug</b> or <b>-d</b></p>
<p>Enable debug/diagnostic messages on stderr.</p>
<p><b>--file=&lt;path&gt;</b> or <b>-f</b></p>
<p>The logfile containing the log messages to create patterns from. To receive the log messages from the standard input (stdin), use <i>-</i>.</p>
<p><b>--iterate-outliers</b> or <b>-o</b></p>
<p>Recursively iterate on the log lines to cover as many log messages with patterns as possible.</p>
<p><b>--named-parsers</b> or <b>-n</b></p>
<p>The number of example log messages to include in the pattern database for every pattern. Default value: <i>1</i></p>
<p><b>--no-parse</b> or <b>-p</b></p>
<p>Do not parse the input file, treat every line as the message part of a log message.</p>
<p><b>--samples=&lt;number-of-samples&gt;</b></p>
<p>Include a generated name in the parsers, for example, <i>.dict.string1</i>, <i>.dict.string2</i>, and so on.</p>
<p><b>--support=&lt;number&gt;</b> or <b>-S</b></p>
<p>A pattern is added to the output pattern database if at least the specified percentage of log messages from the input logfile match the pattern. For example, if the input logfile contains 1000 log messages and the <i>--support=3.0</i> option is used, a pattern is created only if the pattern matches at least 3 percent of the log messages (that is, 30 log messages). If patternize does not create enough patterns, try to decrease the support value.</p><p>Default value: <i>4.8</i></p> <p><b>--verbose</b> or <b>-v</b></p>
<p>Enable verbose messages on stderr.</p>
<p>Example:</p>
 <pre>pdbtool patternize --support=2.5 --file=/var/log/messages</pre> <h2>THE TEST COMMAND</h2>
<p><b>test</b> [options]</p>
<p>Use the <b>test</b> command to validate a pattern database XML file. Note that you must have the <b>xmllint</b> application installed. The <b>test</b> command is available only in version 3.2 and later.</p>
<p><b>--color-out</b> or <b>-c</b></p>
<p>Enable coloring in terminal output.</p>
<p><b>--debug</b> or <b>-d</b></p>
<p>Enable debug/diagnostic messages on stderr.</p>
<p><b>--debug</b> or <b>-D</b></p>
<p>Print debugging information on non-matching patterns.</p>
<p><b>--rule-id</b> or <b>-r</b></p>
<p>Test only the patterndb rule (specified by its rule id) against its example.</p>
<p><b>--validate</b></p>
<p>Validate a pattern database XML file.</p>
<p><b>--verbose</b> or <b>-v</b></p>
<p>Enable verbose messages on stderr.</p>
<p>Example:</p>
 <pre>pdbtool test --validate /home/me/mypatterndb.pdb</pre> <h2>FILES</h2>
<p>/usr/</p>
<p>/etc/syslog-ng/syslog-ng.conf</p> <h2>SEE ALSO</h2>
<p><b></b><b>The syslog-ng Administrator Guide</b>[1]</p>
<p><b><a href="/docs/linux/man/5-syslog-ng-conf/">syslog-ng.conf</a></b>(5)</p>
<p><b><a href="/docs/linux/man/8-syslog-ng/">syslog-ng</a></b>(8)</p>

<p><br/>
<b>Note</b>
</p><p>For the detailed documentation of see <b></b><b>The 4.8 Administrator Guide</b>[2]</p>
<p>If you experience any problems or need help with syslog-ng, visit the <b></b><b>syslog-ng mailing list</b>[3].</p>
<p>For news and notifications about of syslog-ng, visit the <b></b><b>syslog-ng blogs</b>[4].</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by the Balabit Documentation Team &lt;documentation@balabit.com&gt;.</p>  <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>The syslog-ng Administrator Guide</b></dd>
</dl>
<p>https://www.balabit.com/support/documentation/</p>
<dl> 
<dt> 2.</dt> 
<dd><b>The 4.8 Administrator Guide</b></dd>
</dl>
<p>https://www.balabit.com/documents/syslog-ng-ose-latest-guides/en/syslog-ng-ose-guide-admin/html/index.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>syslog-ng mailing list</b></dd>
</dl>
<p>https://lists.balabit.hu/mailman/listinfo/syslog-ng</p>
<dl> 
<dt> 4.</dt> 
<dd><b>syslog-ng blogs</b></dd>
</dl>
<p>https://syslog-ng.org/blogs/</p>
