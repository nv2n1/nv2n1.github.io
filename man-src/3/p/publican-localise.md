---
title: "Publican::Localise(3)"
name: "publican-localise"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publican-localise/"
description: "Publican::Localise – Publican localisation utilities."
---

<p>Publican::Localise – Publican localisation utilities.</p>
<p>#...any methods you might want all your languages to share...</p>
<p># And, assuming you want the base class to be an _AUTO lexicon, # as is discussed a few sections up:</p> <h3>fallback_language_classes</h3>
<p>fallback to en for unknown locales</p> <h2>package Publican::Localise::de_de; use base qw(Locale::Maketext::Gettext);</h2>
<p>return 1;</p>
<p>package Publican::Localise::zh_tw; use base qw(Locale::Maketext::Gettext);</p>
<p>return 1;</p>
<p>package Publican::Localise::zh_cn; use base qw(Locale::Maketext::Gettext);</p>
<p>return 1;</p> <h2>BUGS AND LIMITATIONS</h2>
<p>None reported.</p>
<p>Please report any bugs or feature requests to &quot;publican-list@redhat.com&quot;, or through the web interface at &lt;https://bugzilla.redhat.com/bugzilla/enter_bug.cgi?product=Publican&amp;amp;component=publican&gt;.</p> <h2>AUTHOR</h2>
<p>Jeff Fearn &quot;&lt;jfearn@redhat.com&gt;&quot;</p>
