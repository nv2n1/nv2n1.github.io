---
title: "Mail::ListDetector(3)"
name: "mail-listdetector"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-listdetector/"
description: "Mail::ListDetector – Perl extension for detecting mailing list messages"
---

<p>Mail::ListDetector – Perl extension for detecting mailing list messages</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::ListDetector;</code></pre><h2>DESCRIPTION</h2>
<p>This module analyzes mail objects in any of the classes handled by Email::Abstract. It returns a Mail::ListDetector::List object representing the mailing list.</p>
<p>The RFC2369 mailing list detector is also capable of matching some Mailman and Ezmlm messages. It is deliberately checked last to allow the more specific Mailman and Ezmlm parsing to happen first, and more accurately identify the type of mailing list involved.</p> <h2>METHODS</h2> <h3>new</h3>
<p>This method is the core of the module. Pass it a mail object, it will either return a Mail::ListDetector::List object that describes the mailing list that the message was posted to, or &quot;undef&quot; if it appears not to have been a mailing list post.</p> <h3>register_plugin($plugin_name)</h3>
<p>Registers a new plugin module that might recognise lists. Should be a subclass of Mail::ListDetector::Detector::Base, and provide the same interface as the other detector modules.</p>
<p>You can eval arbitrary perl code with this, so don't do that if that's not what you want.</p> <h2>EMAILS USED</h2>
<p>This module includes a number of sample emails from various mailing lists. In all cases, mails are used with permission of the author, and must not be distributed separately from this archive. If you believe I may have accidentally used your email or content without permission, contact me, and if this turns out to be the case I will immediately remove it from the latest version of the archive.</p> <h2>BUGS</h2>
<ul> <li>A lot of the code applies fairly simple regular expressions to email address to extract information. This may fall over for really weird email addresses, but I'm hoping no-one will use those for names of mailing lists.</li> <li>The majordomo and smartlist recognisers don't have much to go on, and therefore are probably not as reliable as the other detectors. This is liable to be hard to fix.</li> <li>Forwarding messages (for example using procmail) can sometimes break the &quot;Sender: &quot; header information needed to recognise some list types.</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Michael Stevens - michael@etla.org.</li> <li>Andy Turner - turner@mikomi.org.</li> <li>Adam Lazur - adam@lazur.org.</li> <li>Peter Oliver - p.d.oliver@mavit.freeserve.co.uk</li> <li>Matthew Walker - matthew@walker.wattle.id.au</li> <li>Tatsuhiko Miyagawa - miyagawa@bulknews.net</li> <li>johnnnnnn - john@phaedrusdeinus.org</li> <li>Mik Firestone - mik@racerx.homedns.org</li> <li>Simon Cozens - simon@simon-cozens.org</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1). The Mail::Audit::List module, which is a convenient way of using Mail::Audit and Mail::ListDetector together.</p>
