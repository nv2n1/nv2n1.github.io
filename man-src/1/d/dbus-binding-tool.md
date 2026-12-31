---

title: "dbus-binding-tool(1)"
name: "dbus-binding-tool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbus-binding-tool/"
description: "dbus-binding-tool – C language dbus-glib bindings generation utility."
---

<p>dbus-binding-tool – C language dbus-glib bindings generation utility.</p> <h2>SYNOPSIS</h2>
<pre><code>dbus-binding-tool [--force] [--help] [--ignore-unsupported] [--mode=pretty|glib-client|glib-server] [--output=file] [--prefix=symbol-prefix] [--version] [file...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dbus-binding-tool</b> is used to expose a GObject via D-Bus, using the deprecated <b>dbus-glib</b> binding for GLib. As input, <b>dbus-binding-tool</b> uses a D-Bus Introspection XML file. As output, the client-side or server-side bindings is generated. This output is a header file which eases the use of a remote D-Bus object. Output is sent to standard out or to the filename specified with the -<b>-output</b> argument.</p> <h2>EXTENDED DESCRIPTION</h2> <h3></h3>
<p>The following is a sample D-Bus Introspection XML file which describes an object that exposes one method, named ManyArgs:</p>

<pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot; ?&gt;
&lt;node name=&quot;/com/example/MyObject&quot;&gt;
  &lt;interface name=&quot;com.example.MyObject&quot;&gt;
    &lt;method name=&quot;ManyArgs&quot;&gt;
      &lt;arg type=&quot;u&quot; name=&quot;x&quot; direction=&quot;in&quot; /&gt;
      &lt;arg type=&quot;s&quot; name=&quot;str&quot; direction=&quot;in&quot; /&gt;
      &lt;arg type=&quot;d&quot; name=&quot;trouble&quot; direction=&quot;in&quot; /&gt;
      &lt;arg type=&quot;d&quot; name=&quot;d_ret&quot; direction=&quot;out&quot; /&gt;
      &lt;arg type=&quot;s&quot; name=&quot;str_ret&quot; direction=&quot;out&quot; /&gt;
    &lt;/method&gt;
  &lt;/interface&gt;
&lt;/node&gt;</pre>
<p><b>dbus-binding-tool</b> supports annotations in the XML format to further control how the bindings are generated.</p> <h3>client-side bindings</h3>
<p>When building client-side bindings, the -<b>-mode=glib-client</b> argument is used. The client-side bindings support the &quot;org.freedesktop.DBus.Glib.NoReply&quot; annotation. This is specified within the &lt;method&gt; tag to indicate that the client is not expecting a reply to the method call, so a reply should not be sent. This is often used to speed up rapid method calls where there are no &quot;out&quot; arguments, and not knowing if the method succeeded is an acceptable compromise to halve the traffic on the bus. For example:</p>

<pre>&lt;method name &quot;FooMethod&quot;&gt;
  [...]
  &lt;annotation name=&quot;org.freedesktop.DBus.GLib.NoReply&quot; value=&quot;yes&quot;/&gt;
  [...]
&lt;/method&gt;</pre> <h3>server-side bindings</h3>
<p>When building server-side bindings, the -<b>-mode=glib-server</b> argument is used. Also the -<b>-prefix</b> argument must be used when building server-side bindings so that functions in the generated output are prefexed with the specified value. The server-side bindings support the following annotations:</p>
<p>&quot;org.freedesktop.DBus.GLib.CSymbol&quot;</p>
<p>This annotation is used to specify the C symbol names for the various types (interface, method, etc.), if it differs from the name D-Bus generates.</p>

<pre>&lt;interface name=&quot;com.example.MyObject&quot;&gt;
  &lt;annotation name=&quot;org.freedesktop.DBus.GLib.CSymbol&quot; value=&quot;my_object&quot;/&gt;
  [...]
  &lt;method name &quot;ManyArgs&quot;&gt;
    &lt;annotation name=&quot;org.freedesktop.DBus.GLib.CSymbol&quot; value=&quot;my_object_many_args&quot;/&gt;
    [...]
  &lt;/method&gt;
&lt;/interface&gt;</pre>
<p>&quot;org.freedesktop.DBus.GLib.Async&quot;</p>
<p>This annotation marks the method implementation as an asynchronous function, which does not return a response straight away but will send the response at some later point to complete the call. This is used to implement non-blocking services where method calls can take time.</p>
<p>When a method is asynchronous, the function prototype is different. It is required that the function conform to the following rules:</p>
<p> <br/> • <br/> The function must return a value of type gboolean; TRUE on success, and FALSE otherwise. <br/> • <br/> The first parameter is a pointer to an instance of the object. <br/> • <br/> Following the object instance pointer are the method input values. <br/> • <br/> The final parameter must be a (DBusGMethodInvocation *). This is used when sending the response message back to the client, by calling dbus_g_method_return or dbus_g_method_return_error. <br/> <br/>
</p>
<p>For example:</p>

<pre>&lt;method name &quot;FooMethod&quot;&gt;
  [...]
  &lt;annotation name=&quot;org.freedesktop.DBus.GLib.Async&quot; value=&quot;yes&quot;/&gt;
  [...]
&lt;/method&gt;</pre>
<p>&quot;org.freedesktop.DBus.GLib.Const&quot;</p>
<p>This attribute can only be applied to &quot;out&quot; &lt;arg&gt; nodes, and specifies that the parameter is not being copied when returned. For example, this turns a 's' argument from a (char **) to a (const char **), and results in the argument not being freed by D-Bus after the message is sent. For example:</p>

<pre>  &lt;arg type=&quot;u&quot; name=&quot;x&quot; direction=&quot;out&quot;&gt;
    &lt;annotation name=&quot;org.freedesktop.DBus.GLib.Const&quot; value=&quot;&quot;/&gt;
  &lt;/arg&gt;</pre>
<p>&quot;org.freedesktop.DBus.GLib.ReturnVal&quot;</p>
<p>This attribute can only be applied to &quot;out&quot; &lt;arg&gt; nodes, and alters the expected function signature. It currently can be set to two values: &quot;&quot; or &quot;error&quot;. The argument marked with this attribute is not returned via a pointer argument, but by the function's return value. If the attribute's value is the empty string, the (GError *) argument is also omitted so there is no standard way to return an error value. This is very useful for interfacing with existing code, as it is possible to match existing APIs. If the attribute's value is &quot;error&quot;, then the final argument is a (GError *) as usual. For example:</p>

<pre>  &lt;arg type=&quot;u&quot; name=&quot;x&quot; direction=&quot;out&quot;&gt;
    &lt;annotation name=&quot;org.freedesktop.DBus.GLib.ReturnVal&quot; value=&quot;&quot;/&gt;
  &lt;/arg&gt;</pre> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<p><b>-</b><b>-force</b></p>
<p> <br/> Overwrite the output file if it already exists with a newer timestamp than the source files.</p>

<p><b>-</b><b>-help</b></p>
<p> <br/> Display usage information.</p>

<p><b>-</b><b>-ignore-unsupported</b></p>
<p> <br/> If set, then unsupported signatures for &lt;method&gt; parameters are ignored.</p>

<p><b>-</b><b>-mode=</b><i>pretty|glib-client|glib-server</i></p>
<p> <br/> If the value is &quot;glib-client&quot;, then client bindings are generated. If the value is &quot;glib-server&quot;, then server bindings are generated. If the value is &quot;pretty&quot;, then the output is in a more human readable format.</p>

<p><b>-</b><b>-output=</b><i>file</i></p>
<p> <br/> Specify the output <i>file</i>.</p>

<p><b>-</b><b>-prefix=</b><i>symbol-prefix</i></p>
<p> <br/> Functions in the generated output are prefixed with the <i>symbol-prefix</i> value.</p>

<p><b>-</b><b>-version</b></p>
<p> <br/> Display the version number of the <b>dbus-binding-tool</b> command.</p>

 <h2>OPERANDS</h2>
<p>The following operands are supported:</p>
<p><b></b><b></b><i>file</i> <br/> A list of one or more input D-Bus Introspection XML files to include in the generated output.</p>

 <h2>FILES</h2>
<p>The following files are used by this application:</p>
<p><b></b><b>${exec_prefix}/bin/dbus-binding-tool</b> <br/> Executable for the D-Bus Binding Tool application.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdbus-codegen/">gdbus-codegen</a></b>(1), <b><a href="/docs/linux/man/1-dbus-cleanup-sockets/">dbus-cleanup-sockets</a></b>(1), <b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), <b><a href="/docs/linux/man/1-dbus-monitor/">dbus-monitor</a></b>(1), <b><a href="/docs/linux/man/1-dbus-send/">dbus-send</a></b>(1), <b><a href="/docs/linux/man/1-dbus-uuidgen/">dbus-uuidgen</a></b>(1)</p> <h2>NOTES</h2>
<p><b>dbus-binding-tool</b> is part of <b>dbus-glib</b>, which is a deprecated D-Bus binding for GLib.</p>
<p>dbus-glib receives minimal maintenance and security fixes for the benefit of projects like Telepathy and NetworkManager that still rely on it, but should not be used in new projects (and existing projects should try to move away from it, too). Please use GDBus, part of GLib since 2.26.</p>
<p><b><a href="/docs/linux/man/1-gdbus-codegen/">gdbus-codegen</a></b>(1) is the GDBus replacement for <b>dbus-binding-tool</b>.</p> <h2>AUTHORS</h2>
<p>Man page written by Brian Cameron, Sun Microsystems Inc., 2009.</p>
