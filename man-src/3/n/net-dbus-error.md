---
title: "Net::DBus::Error(3)"
name: "net-dbus-error"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-error/"
description: "Net::DBus::Error – Error details for remote method invocation"
---

<p>Net::DBus::Error – Error details for remote method invocation</p> <h2>SYNOPSIS</h2>
<pre><code>  package Music::Player::UnknownFormat;
  use base qw(Net::DBus::Error);
  # Define an error type for unknown track encoding type
  # for a music player service
  sub new {
      my $proto = shift;
      my $class = ref($proto) || $proto;
      my $self = $class-&gt;SUPER::new(name =&gt; "org.example.music.UnknownFormat",
                                    message =&gt; "Unknown track encoding format");
  }
  package Music::Player::Engine;
  ...snip...
  # Play either mp3 or ogg music tracks, otherwise
  # thrown an error
  sub play {
      my $self = shift;
      my $url = shift;
      if ($url =~ /\.(mp3|ogg)$/) {
          ...play the track
      } else {
         die Music::Player::UnknownFormat-&gt;new();
      }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This objects provides for strongly typed error handling. Normally a service would simply call</p>

<pre>  die &quot;some message text&quot;
</pre>
<p>When returning the error condition to the calling DBus client, the message is associated with a generic error code or &quot;org.freedesktop.DBus.Failed&quot;. While this suffices for many applications, occasionally it is desirable to be able to catch and handle specific error conditions. For such scenarios the service should create subclasses of the &quot;Net::DBus::Error&quot; object providing in a custom error name. This error name is then sent back to the client instead of the genreic &quot;org.freedesktop.DBus.Failed&quot; code.</p> <h2>METHODS</h2>
<dl> 
<dt>my $error = Net::DBus::Error-&gt;new(name =&gt; $error_name, message =&gt; $description);</dt> 
<dd>Creates a new error object whose name is given by the &quot;name&quot; parameter, and long descriptive text is provided by the &quot;message&quot; parameter. The &quot;name&quot; parameter has certain formatting rules which must be adhered to. It must only contain the letters 'a'-'Z', '0'-'9', '-', '_' and '.'. There must be at least two components separated by a '.', For example a valid name is 'org.example.Music.UnknownFormat'.</dd> 
<dt>$error-&gt;name</dt> 
<dd>Returns the DBus error name associated with the object.</dd> 
<dt>$error-&gt;message</dt> 
<dd>Returns the descriptive text/message associated with the error condition.</dd> 
<dt>$error-&gt;stringify</dt> 
<dd>Formats the error as a string in a manner suitable for printing out / logging / displaying to the user, etc.</dd>
</dl> <h2>AUTHOR</h2>
<p>Daniel P. Berrange</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2011 Daniel P. Berrange</p> <h2>SEE ALSO</h2>
<p>Net::DBus, Net::DBus::Object</p>
