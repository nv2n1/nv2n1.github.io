---
title: "named-checkconf(1)"
name: "named-checkconf"
section: "1"
letter: "n"
url: "/docs/linux/man/1-named-checkconf/"
description: "named-checkconf – named configuration file syntax checking tool"
---

<p>named-checkconf – named configuration file syntax checking tool</p> <h2>SYNOPSIS</h2>
<pre><code>named-checkconf [-achjklvz] [-p [-x ]] [-t directory] {filename}</code></pre><h2>DESCRIPTION</h2>
<p><b>named-checkconf</b> checks the syntax, but not the semantics, of a <b>named</b> configuration file. The file, along with all files included by it, is parsed and checked for syntax errors. If no file is specified, <b>/etc/bind/named.conf</b> is read by default.</p>
<p>Note: files that <b>named</b> reads in separate parser contexts, such as <b>rndc.conf</b> or <b>rndc.key</b>, are not automatically read by <b>named-checkconf</b>. Configuration errors in these files may cause <b>named</b> to fail to run, even if <b>named-checkconf</b> was successful. However, <b>named-checkconf</b> can be run on these files explicitly.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a</b></dt> 
<dd>Don't check the <i>dnssec-policy</i>'s DNSSEC key algorithms against those supported by the crypto provider. This is useful when checking a <i>named.conf</i> intended to be run on another machine with possibly a different set of supported DNSSEC key algorithms.</dd>
</dl><dl> 
<dt><b>-h</b></dt> 
<dd>This option prints the usage summary and exits.</dd>
</dl><dl> 
<dt><b>-j</b></dt> 
<dd>When loading a zonefile, this option instructs <b>named</b> to read the journal if it exists.</dd>
</dl><dl> 
<dt><b>-k</b></dt> 
<dd>Check the <i>dnssec-policy</i>'s DNSSEC keys against the key files in the <i>key-directory</i>. This is useful when checking a <i>named.conf</i> to ensure a DNSSEC policy matches the existing keys.</dd>
</dl><dl> 
<dt><b>-l</b></dt> 
<dd>This option lists all the configured zones. Each line of output contains the zone name, class (e.g. IN), view, and type (e.g. primary or secondary).</dd>
</dl><dl> 
<dt><b>-c</b></dt> 
<dd>This option specifies that only the &quot;core&quot; configuration should be checked. This suppresses the loading of plugin modules, and causes all parameters to <b>plugin</b> statements to be ignored.</dd>
</dl><dl> 
<dt><b>-i</b></dt> 
<dd>This option ignores warnings on deprecated options.</dd>
</dl><dl> 
<dt><b>-p</b></dt> 
<dd>This option prints out the <b>named.conf</b> and included files in canonical form if no errors were detected. See also the <b>-x</b> option.</dd>
</dl><dl> 
<dt><b>-t directory</b></dt> 
<dd>This option instructs <b>named</b> to chroot to <b>directory</b>, so that <b>include</b> directives in the configuration file are processed as if run by a similarly chrooted <b>named</b>.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>This option prints the version of the <b>named-checkconf</b> program and exits.</dd>
</dl><dl> 
<dt><b>-x</b></dt> 
<dd>When printing the configuration files in canonical form, this option obscures shared secrets by replacing them with strings of question marks (<b>?</b>). This allows the contents of <b>named.conf</b> and related files to be shared - for example, when submitting bug reports - without compromising private data. This option cannot be used without <b>-p</b>.</dd>
</dl><dl> 
<dt><b>-z</b></dt> 
<dd>This option performs a test load of all zones of type <b>primary</b> found in <b>named.conf</b>.</dd>
</dl><dl> 
<dt><b>filename</b></dt> 
<dd>This indicates the name of the configuration file to be checked. If not specified, it defaults to <b>/etc/bind/named.conf</b>.</dd>
</dl><h2>RETURN VALUES</h2>
<p><b>named-checkconf</b> returns an exit status of 1 if errors were detected and 0 otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-named/">named</a>(8)</b>, <b><a href="/docs/linux/man/8-named-checkzone/">named-checkzone</a>(8)</b>, BIND 9 Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
