---

title: "wvdialconf(1)"
name: "wvdialconf"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wvdialconf/"
description: "wvdialconf – build a configuration file for wvdial(1)"
---

<p>wvdialconf – build a configuration file for <b><a href="/docs/linux/man/1-wvdial/">wvdial</a></b>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>wvdialconf /etc/wvdial.conf</code></pre><h2>DESCRIPTION</h2>
<p><b>wvdialconf</b> detects your modem, its maximum baud rate, and a good initialization string and generates or updates the <b><a href="/docs/linux/man/1-wvdial/">wvdial</a></b>(1) configuration file based on this information.</p>
<p><b>wvdialconf</b> is completely non-interactive. You still need to edit <i>/etc/wvdial.conf</i> to specify the phone number, login name, and password of your internet account in order for <b><a href="/docs/linux/man/1-wvdial/">wvdial</a></b>(1) to work.</p>
<p>It is safe to run <b>wvdialconf</b> if a configuration file already exists. In that case, only the <i>Modem</i>, <i>Baud</i>, <i>Init</i>, and <i>Init2</i> options are changed in the <i>[Dialer Defaults]</i> section, and only if autodetection is successful.</p> <h2>BUGS</h2>
<p>We're willing to entertain the possibility. Let us know if you have any problems by sending an e-mail to <b>&lt;wvdial-list@lists.nit.ca&gt;</b>.</p> <h2>DIAGNOSTICS</h2>
<p>An exit status of 0 means that a modem was detected and the configuration file was updated successfully.</p>
<p>Any other value means that something went wrong and the configuration file was unchanged.</p> <h2>AUTHORS</h2>
<p>Dave Coombs and Avery Pennarun for Net Integration Technologies.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wvdial/">wvdial</a></b>(1), <b><a href="/docs/linux/man/5-wvdial-conf/">wvdial.conf</a></b>(5).</p>
