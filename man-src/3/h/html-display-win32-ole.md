---
title: "HTML::Display::Win32::OLE(3)"
name: "html-display-win32-ole"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-display-win32-ole/"
description: "HTML::Display::Win32::OLE – use an OLE object to display HTML"
---

<p>HTML::Display::Win32::OLE – use an OLE object to display HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  package HTML::Display::Win32::OleControl;
  use parent 'HTML::Display::Win32::OLE';
  sub new {
    my $class = shift;
    $class-&gt;SUPER::new( app_string =&gt; "FooBrowser.Application", @_ );
    $self;
  };
  my $browser = HTML::Display-&gt;new(
    class =&gt; 'HTML::Display::Win32::OleControl',
  );
  $browser-&gt;display("&lt;html&gt;&lt;body&gt;&lt;h1&gt;Hello world!&lt;/h1&gt;&lt;/body&gt;&lt;/html&gt;");</code></pre><h3>setup</h3><p>"setup" is a method you can override to provide initial setup of your OLE control. It is called after the control is instantiated for the first time.</p><h3>control</h3><p>This initializes the OLE control and returns it. Only one control is initialized for each object instance. You don't need to store it separately.</p><h2>AUTHOR</h2>
<p>Copyright (c) 2004-2007 Max Maischein &quot;&lt;corion@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
