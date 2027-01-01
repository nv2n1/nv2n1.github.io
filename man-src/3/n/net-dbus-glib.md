---
title: "Net::DBus::GLib(3)"
name: "net-dbus-glib"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dbus-glib/"
description: "Net::DBus::GLib – Perl extension for the DBus GLib bindings"
---

<p>Net::DBus::GLib – Perl extension for the DBus GLib bindings</p> <h2>SYNOPSIS</h2>
<pre><code>  ####### Attaching to the bus ###########
  use Net::DBus::GLib;
  # Find the most appropriate bus
  my $bus = Net::DBus::GLib-&gt;find;
  # ... or explicitly go for the session bus
  my $bus = Net::DBus::GLib-&gt;session;
  # .... or explicitly go for the system bus
  my $bus = Net::DBus::GLib-&gt;system</code></pre><h2>DESCRIPTION</h2>
<p>Net::DBus::GLib provides an extension to the Net::DBus module allowing integration with the GLib mainloop. To integrate with the main loop, simply get a connection to the bus via the methods in Net::DBus::GLib rather than the usual Net::DBus module. That's it - every other API remains the same.</p> <h2>EXAMPLE</h2>
<p>As an example service using the GLib main loop, assuming that SomeObject inherits from Net::DBus::Service</p>

<pre>  my $bus = Net::DBus::GLib-&gt;session();
  my $service = $bus-&gt;export_service(&quot;org.designfu.SampleService&quot;);
  my $object = SomeObject-&gt;new($service);
  Glib::MainLoop-&gt;new()-&gt;run();
</pre>
<p>And as an example client</p>

<pre>  my $bus = Net::DBus::GLib-&gt;session();
  my $service = $bus-&gt;get_service(&quot;org.designfu.SampleService&quot;);
  my $object = $service-&gt;get_object(&quot;/SomeObject&quot;);
  my $list = $object-&gt;HelloWorld(&quot;Hello from example-client.pl!&quot;);
</pre> <h2>METHODS</h2>
<dl> 
<dt>my $bus = Net::DBus::GLib-&gt;find(%params);</dt> 
<dd>Search for the most appropriate bus to connect to and return a connection to it. For details of the heuristics used, consult the method of the same name in &quot;Net::DBus&quot;. The %params hash may contain an additional entry with a name of &quot;context&quot;. This can be a reference to an instance of the &quot;Glib::MainContext&quot; object; if omitted, the default GLib context will be used.</dd> 
<dt>my $bus = Net::DBus::GLib-&gt;system(%params);</dt> 
<dd>Return a handle for the system message bus. For further details on this method, consult to the method of the same name in Net::DBus. The %params hash may contain an additional entry with a name of &quot;context&quot;. This can be a reference to an instance of the &quot;Glib::MainContext&quot; object; if omitted, the default GLib context will be used.</dd> 
<dt>my $bus = Net::DBus::GLib-&gt;session(%params);</dt> 
<dd>Return a handle for the session message bus. For further details on this method, consult to the method of the same name in Net::DBus. The %params hash may contain an additional entry with a name of &quot;context&quot;. This can be a reference to an instance of the &quot;Glib::MainContext&quot; object; if omitted, the default GLib context will be used.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::DBus, Glib, Glib::MainLoop &quot;http://dbus.freedesktop.org&quot;, &quot;http://gtk.org&quot;</p> <h2>AUTHOR</h2>
<p>Daniel Berrange &lt;dan@berrange.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006-2008 by Daniel Berrange</p>
