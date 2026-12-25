---

title: "sievec(1)"
name: "sievec"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sievec/"
description: "sievec – Pigeonhole's Sieve script compiler"
---

<p><b>sievec</b> - Pigeonhole's Sieve script compiler</p> <h2>SYNOPSIS</h2>
<pre><code>sievec [options] script-file
    [out-file]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sievec</b> command is part of Pigeonhole (<a href="/docs/linux/man/7-pigeonhole/">pigeonhole</a>(7)), which adds Sieve (RFC 5228) and ManageSieve (RFC 5804) support to Dovecot (<a href="/docs/linux/man/1-dovecot/">dovecot</a>(1)).</p>
<p>Using the <b>sievec</b> command, Sieve scripts can be compiled into a binary representation. The resulting binary can be used directly to process e-mail messages during the delivery process. The delivery of mail messages and - by means of the LDA Sieve plugin - also the execution of Sieve scripts is performed by Dovecot's local delivery agent (LDA) called <a href="/docs/linux/man/1-dovecot-lda/">dovecot-lda</a>(1).</p>
<p>Usually, it is not necessary to compile the Sieve script manually using <b>sievec</b>, because <a href="/docs/linux/man/1-dovecot-lda/">dovecot-lda</a>(1) will do this automatically if the binary is missing. However, in some cases <a href="/docs/linux/man/1-dovecot-lda/">dovecot-lda</a>(1) does not have permission to write the compiled binary to disk, forcing it to recompile the script every time it is executed. Using the <b>sievec</b> tool, this can be performed manually by an authorized user to increase performance.</p>
<p>The Pigeonhole Sieve implementation recognizes files with a <b>.sieve</b> extension as Sieve scripts and corresponding files with a <b>.svbin</b> extension as the associated compiled binary. This means for example that Dovecot's LDA process will first look for a binary file &quot;dovecot.svbin&quot; when it needs to execute &quot;dovecot.sieve&quot;. It will compile a new binary when it is missing or outdated.</p>
<p>The <b>sievec</b> command is also useful to verify Sieve scripts before using. Additionally, with the <b>-d</b> option it can output a textual (and thus human-readable) dump of the generated Sieve code to the specified file. The output is then identical to what the <a href="/docs/linux/man/1-sieve-dump/">sieve-dump</a>(1) command produces for a stored binary file. This output is mainly useful to find bugs in the compiler that yield corrupt binaries.</p> <h2>OPTIONS</h2>
<p><b>-c</b> <i>config-file</i></p> <p>Alternative Dovecot configuration file path.</p> 

<p><b>-d</b></p> <p>Don't write the binary to <i>out-file</i>, but write a textual dump of the binary instead. In this context, the <i>out-file</i> value '-' has special meaning: it causes the textual dump to be written to <b>stdout</b>. The <i>out-file</i> argument may also be omitted, which has the same effect as '-'. The output is identical to what the <a href="/docs/linux/man/1-sieve-dump/">sieve-dump</a>(1) command produces for a compiled Sieve binary file. Note that this option is not allowed when the <i>out-file</i> argument is a directory.</p> 

<p><b>-D</b></p> <p>Enable Sieve debugging.</p> 

<p><b>-o</b> <i>setting</i><b>=</b><i>value</i></p> <p>Overrides the configuration <i>setting</i> from <i>/etc/dovecot/dovecot.conf</i> and from the userdb with the given <i>value</i>. In order to override multiple settings, the <b>-o</b> option may be specified multiple times.</p> 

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
<p><i>script-file</i></p> <p>Specifies the script to be compiled. If the <i>script-file</i> argument is a directory, all files in that directory with a <i>.sieve</i> extension are compiled into a corresponding <i>.svbin</i> binary file. The compilation is not halted upon errors; it attempts to compile as many scripts in the directory as possible. Note that the <b>-d</b> option and the <i>out-file</i> argument are not allowed when the <i>script-file</i> argument is a directory.</p> 

<p><i>out-file</i></p> <p>Specifies where the (binary) output is to be written. This argument is optional. If this argument is omitted, a binary compiled from &lt;scriptname&gt;.sieve is saved as &lt;scriptname&gt;.svbin. If this argument is omitted and <b>-b</b> is specified, the binary dump is output to <b>stdout</b>.</p> 
 <h2>EXIT STATUS</h2>
<p><b>sievec</b> will exit with one of the following values:</p>
<p><b>0</b></p> <p>Compile was successful. (EX_OK, EXIT_SUCCESS)</p> 

<p><b>1</b></p> <p>Operation failed. This is returned for almost all failures. (EXIT_FAILURE)</p> 

<p><b>64</b></p> <p>Invalid parameter given. (EX_USAGE)</p> 

<p><b>67</b></p> <p>User does not exist.</p> 

<p><b>68</b></p> <p>Input file, address or other resource does not exist.</p> 

<p><b>73</b></p> <p>Cannot create output file.</p> 

<p><b>77</b></p> <p>Permission error.</p> 

<p><b>78</b></p> <p>Configuration error.</p> 

<p><b>127</b></p> <p>Unknown error.</p> 
 <h2>FILES</h2>
<p><i>/etc/dovecot/dovecot.conf</i></p> <p>Dovecot's main configuration file.</p> 

<p><i>/etc/dovecot/conf.d/90-sieve.conf</i></p> <p>Sieve interpreter settings (included from Dovecot's main</p> 
 <p>configuration file)</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dovecot/">dovecot</a>(1), <a href="/docs/linux/man/1-dovecot-lda/">dovecot-lda</a>(1), <a href="/docs/linux/man/1-sieve-dump/">sieve-dump</a>(1), <a href="/docs/linux/man/1-sieve-filter/">sieve-filter</a>(1), <a href="/docs/linux/man/1-sieve-test/">sieve-test</a>(1), <a href="/docs/linux/man/7-pigeonhole/">pigeonhole</a>(7)</p>
