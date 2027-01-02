---
title: "gct-tool(1)"
name: "gct-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gct-tool/"
description: "gct-tool – Command line tool for manipulation of Gwenhywfar CryptTokens."
---

<p>gct-tool – Command line tool for manipulation of Gwenhywfar CryptTokens.</p> <h2>SYNOPSIS</h2>
<pre><code>gct-tool [global options] &lt;command&gt; [command options]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>gct-tool</i> command can be used for manipulation of Gwenhywfar CryptTokens. AqBanking uses such Gwenhywfar CryptTokens to handle the various authentication mechanisms (like chipcards or key files) in a unified fashion.</p> <h2>OPTIONS</h2>
<p>-C PARAM, --cfgfile=PARAM</p>
<p>Specify the configuration file</p>
<p>--forcepin</p>
<p>force pin entry even if the error counter is not zero</p>
<p>-h, --help</p>
<p>Show this help screen</p> <h2>COMMANDS</h2>
<p>create</p>
<p>This command creates a crypt token</p>
<p>showuser</p>
<p>Display user data stored on the token</p>
<p>showkey</p>
<p>Display key info stored on the token</p>
<p>genkey</p>
<p>Generate keys on crypt token</p>
<p>activateKey</p>
<p>Activate keys on crypt token</p>
<p>update</p>
<p>Update Crypt Token to newer version (e.g. OpenHBCI key files</p>
<p>setsignseq</p>
<p>Set signature counter</p>
<p>changepin</p>
<p>Change pin of the crypt token</p>
<p>setkey, hashTree, checkTree, showpasswords</p>
<p>Display passwords store in a GWEN_PASSWD_STORE file</p>
<p>setsignseq</p>
<p>Set the signature sequence counter of a Gwenhywfar CryptToken.</p>
<p>changepin</p>
<p>Change the PIN of a Gwenhywfar CryptToken.</p>
<p>For help on options available to specific commands, run gct-tool &lt;COMMAND&gt; --help.</p> <h2>BUGS</h2>
<p>Probably lots, please post them to the mailing list (see Resources below) when you find them.</p> <h2>COPYING</h2>
<p>Copyright (C) Martin Preuß. Free use of this software is granted under the terms of the GNU Lesser General Public License (LGPL).</p>
<p>The manpage was composed by Micha Lenk and converted by the nifty tool Asciidoctor into a manpage.</p> <h2>AUTHOR</h2>
<p>Micha Lenk</p>
