---

title: "wvdial(1)"
name: "wvdial"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wvdial/"
description: "wvdial – PPP dialer with built-in intelligence."
---

<p>wvdial – PPP dialer with built-in intelligence.</p> <h2>SYNOPSIS</h2>
<pre><code>wvdial [ OPTIONS ] [ SECTION ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>wvdial</b> is an intelligent PPP dialer, which means that it dials a modem and starts PPP in order to connect to the Internet. It is something like the <b><a href="/docs/linux/man/8-chat/">chat</a></b>(8) program, except that it uses heuristics to guess how to dial and log into your server rather than forcing you to write a login script.</p>
<p>When <b>wvdial</b> starts, it first loads its configuration from <i>/etc/wvdial.conf</i> and <i>~/.wvdialrc</i> which contains basic information about the modem port, speed, and init string, along with information about your Internet Service Provider (ISP), such as the phone number, your username, and your password.</p>
<p>Then it initializes your modem and dials the server and waits for a connection (a CONNECT string from the modem). It understands and responds to typical connection problems (like BUSY and NO DIALTONE).</p>
<p>Any time after connecting, <b>wvdial</b> will start PPP if it sees a PPP sequence from the server. Otherwise, it tries to convince the server to start PPP by doing the following:</p>
<ul> <li>responding to any login/password prompts it sees;</li> <li>interpreting “choose one of the following”-style menus;</li> <li>eventually, sending the word “ppp” (a common terminal server command).</li>
</ul>
<p>If all of this fails, <b>wvdial</b> just runs <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8) and hopes for the best. It will bring up the connection, and then wait patiently for you to drop the link by pressing CTRL-C.</p> <h2>OPTIONS</h2>
<p>Several options are recognized by <b>wvdial</b>.</p>
<dl> 
<dt><b>-c, --chat</b></dt> 
<dd>Run wvdial as a chat replacement from within pppd, instead of the more normal method of having wvdial negotiate the connection and then call pppd.</dd> 
<dt><b>-C, --config=CONFIGFILE</b></dt> 
<dd>Run wvdial with CONFIGFILE as the configuration file, instead of <i>/etc/wvdial.conf</i>. This is mainly useful only if you want to have per-user configurations, or you want to avoid having dial-up information (usernames, passwords, calling card numbers, etc.) in a system wide configuration file.</dd> 
<dt><b>-n, --no-syslog</b></dt> 
<dd>Don't output debug information to the syslog daemon (only useful together with --chat).</dd>
</dl>
<p><b>wvdial</b> is normally run without command line options, in which case it reads its configuration from the <i>[Dialer Defaults]</i> section of <i>/etc/wvdial.conf</i>. (The configuration file is described in more detail in <b><a href="/docs/linux/man/5-wvdial-conf/">wvdial.conf</a></b>(5) manual page.)</p>
<p>One or more <i>SECTION</i>s of <i>/etc/wvdial.conf</i> may be specified on the command line. Settings in these sections will override settings in <i>[Dialer Defaults]</i>.</p>
<p>For example, the command:</p>
<p><b>wvdial phone2</b></p><p>will read default options from the <i>[Dialer Defaults]</i> section, then override any or all of the options with those found in the <i>[Dialer phone2]</i> section.</p><p>If more than one section is specified, they are processed in the order they are given. Each section will override all the sections that came before it.</p>
<p>For example, the command:</p>
<p><b>wvdial phone2 pulse shh</b></p><p>will read default options from the <i>[Dialer Defaults]</i> section, then override any or all of the options with those found in the <i>[Dialer phone2]</i> section, followed by the <i>[Dialer pulse]</i> section, and lastly the <i>[Dialer shh]</i> section.</p><p>Using this method, it is possible to easily configure <b>wvdial</b> to switch between different internet providers, modem init strings, account names, and so on without specifying the same configuration information over and over.</p> <h2>BUGS</h2>
<p>“Intelligent” programs are frustrating when they don't work right. This version of <b>wvdial</b> has only minimal support for disabling or overriding its “intelligence”, with the “Stupid Mode”, “Login Prompt”, and “Password Prompt” options. So, in general if you have a nice ISP, it will probably work, and if you have a weird ISP, it might not.</p>
<p>Still, it's not much good if it doesn't work for you, right? Don't be fooled by the fact that <b>wvdial</b> finally made it to version 1.00; it could well contain many bugs and misfeatures. Let us know if you have problems by sending e-mail to <b>&lt;wvdial-list@lists.nit.ca&gt;</b>.</p>
<p>You may encounter some error messages if you don't have write access to <b>/etc/ppp/pap-secrets</b> and <b>/etc/ppp/chap-secrets</b>. Unfortunately, there's really no nice way around this yet.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/wvdial.conf</dt> 
<dd>Configuration file which contains modem, dialing, and login information. See <b><a href="/docs/linux/man/5-wvdial-conf/">wvdial.conf</a></b>(5).</dd> 
<dt>/dev/ttyS*</dt> 
<dd>Serial port devices.</dd> 
<dt>/etc/ppp/peers/wvdial</dt> 
<dd>Required for correct authentication in pppd version 2.3.0 or newer.</dd> 
<dt>/etc/ppp/{pap,chap}-secrets</dt> 
<dd>Contains a list of usernames and passwords used by pppd for authentication. <b>wvdial</b> maintains this list automatically.</dd>
</dl> <h2>AUTHORS</h2>
<p>Dave Coombs and Avery Pennarun for Net Integration Technologies. We would also like to thank SuSE and RedHat for adding a number of various cool features to <b>wvdial</b>. Thanks guys!</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-wvdial-conf/">wvdial.conf</a></b>(5), <b><a href="/docs/linux/man/1-wvdialconf/">wvdialconf</a></b>(1), <b><a href="/docs/linux/man/8-pppd/">pppd</a></b>(8), <b><a href="/docs/linux/man/8-chat/">chat</a></b>(8).</p>
