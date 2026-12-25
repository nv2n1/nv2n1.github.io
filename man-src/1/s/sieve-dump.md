---

title: "sieve-dump(1)"
name: "sieve-dump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sieve-dump/"
description: "sieve-dump – Pigeonhole's Sieve script binary dump tool"
---

<p><b>sieve-dump</b> - Pigeonhole's Sieve script binary dump tool</p> <h2>SYNOPSIS</h2>
<pre><code>sieve-dump [options] sieve-binary
    [out-file]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sieve-dump</b> command is part of Pigeonhole (<a href="/docs/linux/man/7-pigeonhole/">pigeonhole</a>(7)), which adds Sieve (RFC 5228) and ManageSieve (RFC 5804) support to Dovecot (<a href="/docs/linux/man/1-dovecot/">dovecot</a>(1)).</p>
<p>Using the <b>sieve-dump</b> command, Sieve binaries, which are produced for instance by <a href="/docs/linux/man/1-sievec/">sievec</a>(1), can be transformed into a human-readable textual representation. This can provide valuable insight in how the Sieve script is executed. This is also particularly useful to view corrupt binaries that can result from bugs in the Sieve implementation. This tool is intended mainly for development purposes, so normally system administrators and users will not need to use this tool.</p>
<p>The format of the output is not explained here in detail, but it should be relatively easy to understand. The Sieve binaries comprise a set of data blocks, each of which can contain arbitrary data. For the base language implementation two blocks are used: the first containing a specification of all required language extensions and the second containing the main Sieve program. Compiled Sieve programs are represented as flat byte code and therefore the dump of the main program is a disassembly listing of the interpreter operations. Extensions can define new operations and use additional blocks. Therefore, the output of <b>sieve-dump</b> depends greatly on the language extensions used when compiling the binary.</p> <h2>OPTIONS</h2>
<p><b>-c</b> <i>config-file</i></p> <p>Alternative Dovecot configuration file path.</p> 

<p><b>-D</b></p> <p>Enable Sieve debugging.</p> 

<p><b>-h</b></p> <p>Produce per-block hexdump output of the whole binary instead of the normal human-readable output.</p> 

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
<p><i>sieve-binary</i></p> <p>Specifies the Sieve binary file that needs to be dumped.</p> 

<p><i>out-file</i></p> <p>Specifies where the output must be written. This argument is optional. If omitted, the output is written to <b>stdout</b>.</p> 
 <h2>EXIT STATUS</h2>
<p><b>sieve-dump</b> will exit with one of the following values:</p>
<p><b>0</b></p> <p>Dump was successful. (EX_OK, EXIT_SUCCESS)</p> 

<p><b>1</b></p> <p>Operation failed. This is returned for almost all failures. (EXIT_FAILURE)</p> 

<p><b>64</b></p> <p>Invalid parameter given. (EX_USAGE)</p> 
 <h2>FILES</h2>
<p><i>/etc/dovecot/dovecot.conf</i></p> <p>Dovecot's main configuration file.</p> 

<p><i>/etc/dovecot/conf.d/90-sieve.conf</i></p> <p>Sieve interpreter settings (included from Dovecot's main</p> 
 <p>configuration file)</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dovecot/">dovecot</a>(1), <a href="/docs/linux/man/1-dovecot-lda/">dovecot-lda</a>(1), <a href="/docs/linux/man/1-sieve-filter/">sieve-filter</a>(1), <a href="/docs/linux/man/1-sieve-test/">sieve-test</a>(1), <a href="/docs/linux/man/1-sievec/">sievec</a>(1), <a href="/docs/linux/man/7-pigeonhole/">pigeonhole</a>(7)</p>
