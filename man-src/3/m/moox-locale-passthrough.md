---
title: "MooX::Locale::Passthrough(3)"
name: "moox-locale-passthrough"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-locale-passthrough/"
description: "MooX::Locale::Passthrough – provide API used in translator modules without translating"
---

<p>MooX::Locale::Passthrough – provide API used in translator modules without translating</p> <h2>SYNOPSIS</h2>
<pre><code>  { package WonderBar;
    use Moo;
    with "MooX::Locale::Passthrough";
    sub tell_me { my $self = shift; $self-&gt;__("Hello world"); }
  }
  WonderBar-&gt;new-&gt;tell_me;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;MooX::Locale::Passthrough&quot; is made to allow CPAN modules use translator API without adding heavy dependencies (external software) or requirements (operating resulting solution).</p>
<p>This software is released together with MooX::Locale::TextDomain::OO, which allowes then to plugin any desired translation.</p> <h2>METHODS</h2> <h3>__ MSGID</h3>
<p>returns MSGID</p> <h3>__n MSGID, MSGID_PLURAL, COUNT</h3>
<p>returns MSGID when count is equal 1, MSGID_PLURAL otherwise</p> <h3>__p MSGCTX, MSGID</h3>
<p>returns MSGID</p> <h2>AUTHOR</h2>
<p>Jens Rehsack, &quot;&lt;rehsack at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-MooX-Locale-Passthrough at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=MooX-Locale-Passthrough&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc MooX::Locale::Passthrough
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=MooX-Locale-Passthrough&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/MooX-Locale-Passthrough&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/m/MooX-Locale-Passthrough&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/MooX-Locale-Passthrough/&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2017 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
