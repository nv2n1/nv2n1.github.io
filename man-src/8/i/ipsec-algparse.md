---
title: "ipsec-algparse(8)"
name: "ipsec-algparse"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsec-algparse/"
description: "ipsec-algparse – utility for verifying IKE and IPsec cryptographic proposal syntax"
---

<p>ipsec-algparse – utility for verifying IKE and IPsec cryptographic proposal syntax</p> <h2>SYNOPSIS</h2>
<pre><code>ipsec algparse [-v1 | -v2 | -v | -verbose | -debug | -p1
    | -p2 | -pfs {yes | no} |
    -fips {yes | no} | -ignore | -impair |
    -nsspw password]
  
  {-tp | -ta | ike=proposals | esp=proposals | ah=proposals
    | proposals}</code></pre><h2>DESCRIPTION</h2>
<p><b>ipsec algparse</b> is a utility that parses and expands and Internet Key Exchange cryptographic proposals using the same syntax as used in the file ipsec.conf (see the description of <b>ike=</b> and <b>esp=</b> in <b>ipsec.conf</b>(5) for details). In addition, <b>ipsec algparse</b> can be used to run the proposal parser or the cryptographic algorithm testsuites.</p>
<p>The following options control what <b>ipsec algparse</b> will parse:</p>
<p><b>ike=</b><b>[</b><i>proposals</i>], <b>esp=</b><b>[</b><i>proposals</i>], <b>ah=</b><b>[</b><i>proposals</i>]</p>
<p>Parse the <i>proposals</i> using the IKE, ESP, or AH proposal parser. When <i>proposals</i> is omitted, display the default IKE, ESP, or AH proposals.</p>
<p><b>proposal</b></p>
<p>Try to parse the proposal using all three of the IKE, ESP, and AH proposal parsers.</p>
<p><b>-tp</b></p>
<p>run the proposal testsuite</p>
<p><b>-ta</b></p>
<p>run the algorithm testsuite</p>
<p>The following options alter the parser behaviour:</p>
<p><b>-v1</b>, <b>-v2</b></p>
<p>Parse the <i>proposals</i> using either the IKEv1 or IKEv2 proposal syntax.</p><p>The default is IKEv2.</p> <p><b>-pfs=yes|no</b></p>
<p>Specify PFS (Perfect Forward Privicy). When <b>yes</b> Diffi-Helman algorithms will be included in the proposal.</p><p>The default is <b>--pfs=no</b>.</p> <p><b>-fips=yes|no</b></p>
<p>Force NSS into FIPS mode.</p><p>The default is determined by the system environment.</p> <p><b>-p1</b>, <b>-p2</b></p>
<p>Specify the parser to use.</p><p>By default, IKEv1 uses the simple (p1) parser, and IKEv2 uses the more complex (p2) parser.</p> <p><b>-nsspw</b></p>
<p>Specify the NSS database password.</p>
<p><b>-impair</b></p>
<p>Impair the parser, disabling all algorithm checks.</p>
<p><b>-ignore</b></p>
<p>Ignore parser errors.</p>
<p><b>-v</b>, <b>-verbose</b></p>
<p>Be more verbose when invoking proposal parser.</p>
<p><b>-d</b>, <b>-debug</b></p>
<p>Enable full debug-logging when invoking the proposal parser.</p> <h2>HISTORY</h2>
<p>Written for the Libreswan project by Andrew Cagney.</p> <h2>AUTHOR</h2>
<p>Andrew Cagney</p>
