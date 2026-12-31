---

title: "import-ferm(1)"
name: "import-ferm"
section: "1"
letter: "i"
url: "/docs/linux/man/1-import-ferm/"
description: "import-ferm – import existing firewall rules into ferm"
---

<p>import-ferm – import existing firewall rules into ferm</p> <h2>SYNOPSIS</h2>
<p>import-ferm &gt; ferm.conf</p><p>iptables-save | import-ferm &gt; ferm.conf</p><p>import-ferm inputfile &gt; ferm.conf</p><h2>DESCRIPTION</h2>
<p>This script helps you with porting an existing IPv4 firewall configuration to ferm. It reads a file generated with <b>iptables-save</b>, and tries to suggest a ferm configuration file.</p>
<p>If no input file was specified on the command line, <b>import-ferm</b> runs <i>iptables-save</i>.</p> <h2>BUGS</h2>
<p>iptables-save older than 1.3 is unable to write valid saves - this is not a bug in <b>import-ferm</b>.</p>
