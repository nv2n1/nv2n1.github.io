---

title: "sieve-test(1)"
name: "sieve-test"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sieve-test/"
description: "sieve-test – Pigeonhole's Sieve script tester"
---

<p><b>sieve-test</b> - Pigeonhole's Sieve script tester</p> <h2>SYNOPSIS</h2>
<pre><code>sieve-test [options] script-file
    mail-file</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sieve-test</b> command is part of Pigeonhole (<a href="/docs/linux/man/7-pigeonhole/">pigeonhole</a>(7)), which adds Sieve (RFC 5228) and ManageSieve (RFC 5804) support to Dovecot (<a href="/docs/linux/man/1-dovecot/">dovecot</a>(1)).</p>
<p>Using the <b>sieve-test</b> command, the execution of Sieve scripts can be tested. This evaluates the script for the provided message, yielding a set of Sieve actions. Unless the <b>-e</b> option is specified, it does not actually execute these actions, meaning that it does not store or forward the message anywhere. Instead, it prints a detailed list of what actions would normally take place. Note that, even when <b>-e</b> is specified, no messages are ever transmitted to remote SMTP recipients. The outgoing messages are always printed to <b>stdout</b> instead.</p>
<p>This is a very useful tool to debug the execution of Sieve scripts. It can be used to verify newly installed scripts for the intended behaviour and it can provide more detailed information about script execution problems that are reported by the Sieve plugin, for example by tracing the execution and evaluation of commands and tests respectively.</p> <h2>OPTIONS</h2>
<p><b>-a</b> <i>orig-recipient-address</i></p> <p>The original envelope recipient address. This is what Sieve's envelope test will compare to when the &quot;to&quot; envelope part is requested. Some tests and actions will also use this as the script owner's e-mail address. If this option is omitted, the recipient address is retrieved from the &quot;Envelope-To:&quot;, or &quot;To:&quot; message headers. If none of these headers is present either, the recipient address defaults to <i></i><i>⟨recipient@example.com⟩</i><i></i>.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Alternative Dovecot configuration file path.</p> 

<p><b>-C</b></p> <p>Force compilation. By default, the compiled binary is stored on disk. When this binary is found during the next execution of <b>sieve-test</b> and its modification time is more recent than the script file, it is used and the script is not compiled again. This option forces the script to be compiled, thus ignoring any present binary. Refer to <a href="/docs/linux/man/1-sievec/">sievec</a>(1) for more information about Sieve compilation.</p> 

<p><b>-D</b></p> <p>Enable Sieve debugging.</p> 

<p><b>-d</b> <i>dump-file</i></p> <p>Causes a dump of the generated code to be written to the specified file. This is identical to the dump produced by <a href="/docs/linux/man/1-sieve-dump/">sieve-dump</a>(1). Using '-' as filename causes the dump to be written to <b>stdout</b>.</p> 

<p><b>-e</b></p> <p>Enables true execution of the set of actions that results from running the script. Use he <b>-o</b> parameter to specify the mail_driver, mail_path and other necessary storage settings. This allows actual delivery of messages can be tested. Note that this will not transmit any messages to remote SMTP recipients. Such actions only print the outgoing message to <b>stdout</b>.</p> 

<p><b>-f</b> <i>envelope-sender</i></p> <p>The envelope sender address (return path). This is what Sieve's envelope test will compare to when the &quot;from&quot; envelope part is requested. Also, this is where response messages are 'sent' to. If this option is omitted, the sender address is retrieved from the &quot;Return-Path:&quot;, &quot;Sender:&quot; or &quot;From:&quot; message headers. If none of these headers is present either, the sender envelope address defaults to <i></i><i>⟨sender@example.com⟩</i><i></i>.</p> 

<p><b>-m</b> <i>default-mailbox</i></p> <p>The mailbox where the keep action stores the message. This is &quot;INBOX&quot; by default.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 

<p><b>-r</b> <i>recipient-address</i></p> <p>The final envelope recipient address. Some tests and actions will use this as the script owner's e-mail address. For example, this is what is used by the vacation action to check whether a reply is appropriate. If the <b>-r</b> option is omitted, the original envelope recipient address will be used instead (see <b>-a</b> option for more info).</p> 

<p><b>-s</b> <i>script-file</i></p> <p>Specify additional scripts to be executed before the main script. Multiple <b>-s</b> arguments are allowed and the specified scripts are executed sequentially in the order specified at the command line.</p> 

<p><b>-t</b> <i>trace-file</i></p> <p>Enables runtime trace debugging. Trace debugging provides detailed insight in the operations performed by the Sieve script. Refer to the runtime trace debugging section below. The trace information is written to the specified file. Using '-' as filename causes the trace data to be written to <b>stdout</b>.</p> 

<p><b>-T</b> <i>trace-option</i></p> <p>Configures runtime trace debugging, which is enabled with the <b>-t</b> option. Refer to the runtime trace debugging section below.</p> 

<p><b>-u</b> <i>user/mask</i></p> <p>Run the <i>command</i> only for the given <i>user</i>. It's also possible to use '<b>*</b>' and '<b>?</b>' wildcards (e.g. -u *@example.org).</p> 

<p><b>-x</b> <i>auth_info</i></p> <p><i>auth_info</i> specifies additional conditions for the <b>user</b> command. The <i>auth_info</i> option string has to be given as <i>name</i> <b>=</b> <i>value</i> pair. For multiple conditions the <b>-x</b> option could be supplied multiple times.</p>
<p>Possible names for the <i>auth_info</i> are:</p>
<p><b>service</b></p> <p>The service for which the userdb lookup should be tested. The value may be the name of a service, commonly used with Dovecot. For example: <b>imap</b>, <b>pop3</b> or <b>smtp</b>.</p> 
<p><b>session</b></p> <p>Session identifier.</p> 
<p><b>lip</b></p> <p>The local IP address (server) for the test.</p> 
<p><b>rip</b></p> <p>The remote IP address (client) for the test.</p> 
<p><b>lport</b></p> <p>The local port, e.g. 143</p> 
<p><b>rport</b></p> <p>The remote port, e.g. 24567</p> 
<p><b>real_lip</b></p> <p>The local IP to which the client connected on this host.</p> 
<p><b>real_rip</b></p> <p>The remote IP where client connected from to this host.</p> 
<p><b>real_lport</b></p> <p>The local port to which client connected to to this host.</p> 
<p><b>real_rport</b></p> <p>The remote port from where the client connected from to this host.</p> 
<p><b>forward_&lt;field&gt;</b></p> <p>Field to forward as %{forward:field} to auth process.</p> 

 <h2>ARGUMENTS</h2>
<p><i>script-file</i></p> <p>Specifies the script to (compile and) execute.</p>
<p>Note that this tool looks for a pre-compiled binary file with a <i>.svbin</i> extension and with basename and path identical to the specified script. Use the <b>-C</b> option to disable this behavior by forcing the script to be compiled into a new binary.</p> 

<p><i>mail-file</i></p> <p>Specifies the file containing the e-mail message to test with.</p> 
 <h2>USAGE</h2> <h3>RUNTIME TRACE DEBUGGING</h3>
<p>Using the <b>-t</b> option, the <b>sieve-test</b> tool can be configured to print detailed trace information on the Sieve script execution to a file or standard output. For example, the encountered commands, the performed tests and the matched values can be printed.</p>
<p>The runtime trace can be configured using the <b>-T</b> option, which can be specified multiple times. It can be used as follows:</p>
<p><b>-T level=...</b></p> <p>Set the detail level of the trace debugging. One of the following</p>
<p>values can be supplied:</p> <p><i>actions</i> (default) : Only print executed action commands, like keep, fileinto, reject and redirect.</p>  <p><i>commands</i> : Print any executed command, excluding test commands.</p>  <p><i>tests</i> : Print all executed commands and performed tests.</p>  <p><i>matching</i> : Print all executed commands, performed tests and the values matched in those tests.</p> 

<p><b>-T debug</b></p> <p>Print debug messages as well. This is usually only useful for developers and is likely to produce messy output.</p> 

<p><b>-T addresses</b></p> <p>Print byte code addresses for the current trace output. Normally, only the current Sieve source code position (line number) is printed. The byte code addresses are equal to those listed in a binary dump produced using the <b>-d</b> option or by the <a href="/docs/linux/man/1-sieve-dump/">sieve-dump</a>(1) command.</p> 
 <h3>DEBUG SIEVE EXTENSION</h3>
<p>To improve script debugging, this Sieve implementation supports a custom Sieve language extension called 'vnd.dovecot.debug'. It adds the <b>debug_log</b> command that allows logging debug messages.</p>
<p>Example:</p>
 <pre>require &quot;vnd.dovecot.debug&quot;;
if header :contains &quot;subject&quot; &quot;hello&quot; {
  debug_log &quot;Subject header contains hello!&quot;;
}</pre> <p>Tools such as <b>sieve-test</b>, <a href="/docs/linux/man/1-sievec/">sievec</a>(1) and <a href="/docs/linux/man/1-sieve-dump/">sieve-dump</a>(1) have support for the vnd.dovecot.debug extension enabled by default and it is not necessary to enable nor possible to disable the availability of the debug extension with the <b>-x</b> option. The logged messages are written to <b>stdout</b> in this case.</p>
<p>In contrast, for the actual Sieve plugin for the Dovecot LDA (<a href="/docs/linux/man/1-dovecot-lda/">dovecot-lda</a>(1)) the vnd.dovecot.debug extension needs to be enabled explicitly using the <b>sieve_extensions</b> setting or <b>sieve_global_extensions</b> setting setting. The messages are then logged to the user's private script log file. If used in a global script, the messages are logged through the default Dovecot logging facility.</p> <h2>EXIT STATUS</h2>
<p><b>sieve-test</b> will exit with one of the following values:</p>
<p><b>0</b></p> <p>Execution was successful. (EX_OK, EXIT_SUCCESS)</p> 

<p><b>1</b></p> <p>Operation failed. This is returned for almost all failures. (EXIT_FAILURE)</p> 

<p><b>64</b></p> <p>Invalid parameter given. (EX_USAGE)</p> 
 <h2>FILES</h2>
<p><i>/etc/dovecot/dovecot.conf</i></p> <p>Dovecot's main configuration file.</p> 

<p><i>/etc/dovecot/conf.d/90-sieve.conf</i></p> <p>Sieve interpreter settings (included from Dovecot's main configuration file)</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dovecot/">dovecot</a>(1), <a href="/docs/linux/man/1-dovecot-lda/">dovecot-lda</a>(1), <a href="/docs/linux/man/1-sieve-dump/">sieve-dump</a>(1), <a href="/docs/linux/man/1-sieve-filter/">sieve-filter</a>(1), <a href="/docs/linux/man/1-sievec/">sievec</a>(1), <a href="/docs/linux/man/7-pigeonhole/">pigeonhole</a>(7)</p>
