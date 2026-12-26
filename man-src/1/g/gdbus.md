---

title: "gdbus(1)"
name: "gdbus"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdbus/"
description: "gdbus – Tool for working with D-Bus objects"
---

<p>gdbus - Tool for working with D-Bus objects</p> <h2>SYNOPSIS</h2>
<pre><code>gdbus introspect [--system | --session | --address address] --dest bus_name --object-path /path/to/object [--xml] [--recurse] [--only-properties]
gdbus monitor [--system | --session | --address address] --dest bus_name [--object-path /path/to/object]
gdbus call [--system | --session | --address address] --dest bus_name --object-path /path/to/object --method org.project.InterfaceName.MethodName [--timeout seconds | --interactive] [ARG…]
gdbus emit [--system | --session | --address address] --object-path /path/to/object --signal org.project.InterfaceName.SignalName [--dest unique_bus_name] [ARG…]
gdbus wait [--system | --session | --address address] --activate bus_name [--timeout seconds] bus_name
gdbus help</code></pre><h2>DESCRIPTION</h2>
<p><b>gdbus</b> is a simple tool for working with D-Bus objects.</p> <h2>COMMANDS</h2>
<p><b>introspect</b></p> <p>Prints out interfaces and property values for a remote object. For this to work, the owner of the object needs to implement the <b>org.freedesktop.DBus.Introspectable</b> interface. If the <b>--xml</b> option is used, the returned introspection XML is printed, otherwise a parsed pretty representation is printed. The <b>--recurse</b> option can be used to introspect children (and their children and so on) and the <b>--only-properties</b> option can be used to only print the interfaces with properties.</p><p><b>monitor</b></p> <p>Monitors one or all objects owned by the owner of <b>bus_name</b>.</p><p><b>call</b></p> <p>Invokes a method on a remote object. Each argument to pass to the method must be specified as a serialized <b>GVariant</b> except that strings do not need explicit quotes. The return values are printed out as serialized <b>GVariant</b> values.</p><p><b>emit</b></p> <p>Emits a signal. Each argument to include in the signal must be specified as a serialized <b>GVariant</b> except that strings do not need explicit quotes.</p><p><b>wait</b></p> <p>Waits until <b>bus_name</b> is owned by some process on the bus. If the <b>--activate</b> is specified, that bus name will be auto-started first. It may be the same as the bus name being waited for, or different.</p><p><b>help</b></p> <p>Prints help and exits.</p><h2>BASH COMPLETION</h2>
<p><b>gdbus</b> ships with a bash completion script to complete commands, destinations, bus names, object paths and interface/method names.</p> <h2>EXAMPLES</h2>
<p>This shows how to introspect an object — note that the value of each property is displayed:</p> 
<pre>$ gdbus introspect --system \
        --dest org.freedesktop.NetworkManager \
        --object-path /org/freedesktop/NetworkManager/Devices/0
node /org/freedesktop/NetworkManager/Devices/0 {
  interface org.freedesktop.DBus.Introspectable {
    methods:
      Introspect(out s data);
  };
  interface org.freedesktop.DBus.Properties {
    methods:
      Get(in  s interface,
          in  s propname,
          out v value);
      Set(in  s interface,
          in  s propname,
          in  v value);
      GetAll(in  s interface,
             out a{sv} props);
  };
  interface org.freedesktop.NetworkManager.Device.Wired {
    signals:
      PropertiesChanged(a{sv} arg_0);
    properties:
      readonly b Carrier = false;
      readonly u Speed = 0;
      readonly s HwAddress = '00:1D:72:88:BE:97';
  };
  interface org.freedesktop.NetworkManager.Device {
    methods:
      Disconnect();
    signals:
      StateChanged(u arg_0,
                   u arg_1,
                   u arg_2);
    properties:
      readonly u DeviceType = 1;
      readonly b Managed = true;
      readwrite o Ip6Config = '/';
      readwrite o Dhcp4Config = '/';
      readwrite o Ip4Config = '/';
      readonly u State = 2;
      readwrite u Ip4Address = 0;
      readonly u Capabilities = 3;
      readonly s Driver = 'e1000e';
      readwrite s Interface = 'eth0';
      readonly s Udi = '/sys/devices/pci0000:00/0000:00:19.0/net/eth0';
  };
};
</pre>
<p>The <b>--recurse</b> and <b>--only-properties</b> options can be useful when wanting to inspect all objects owned by a particular process:</p> 
<pre>$ gdbus introspect --system --dest org.freedesktop.UPower --object-path / --recurse  --only-properties
node / {
  node /org {
    node /org/freedesktop {
      node /org/freedesktop/UPower {
        interface org.freedesktop.UPower {
          properties:
            readonly b IsDocked = true;
            readonly b LidForceSleep = false;
            readonly b LidIsPresent = false;
            readonly b LidIsClosed = false;
            readonly b OnLowBattery = false;
            readonly b OnBattery = false;
            readonly b CanHibernate = true;
            readonly b CanSuspend = true;
            readonly s DaemonVersion = '0.9.10';
        };
        node /org/freedesktop/UPower/Policy {
        };
        node /org/freedesktop/UPower/Wakeups {
          interface org.freedesktop.UPower.Wakeups {
            properties:
              readonly b HasCapability = true;
          };
        };
      };
    };
  };
};
</pre>
<p>In a similar fashion, the <b>introspect</b> command can be used to learn details about the <b>Notify</b> method:</p> 
<pre>[…]
  interface org.freedesktop.Notifications {
    methods:
      GetServerInformation(out s return_name,
                           out s return_vendor,
                           out s return_version,
                           out s return_spec_version);
      GetCapabilities(out as return_caps);
      CloseNotification(in  u id);
      Notify(in  s app_name,
             in  u id,
             in  s icon,
             in  s summary,
             in  s body,
             in  as actions,
             in  a{sv} hints,
             in  i timeout,
             out u return_id);
  };
[…]
</pre>
<p>With this information, it’s easy to use the <b>call</b> command to display a notification:</p> 
<pre>$ gdbus call --session \
             --dest org.freedesktop.Notifications \
             --object-path /org/freedesktop/Notifications \
             --method org.freedesktop.Notifications.Notify \
             my_app_name \
             42 \
             gtk-dialog-info \
             &quot;The Summary&quot; \
             &quot;Here’s the body of the notification&quot; \
             [] \
             {} \
             5000
(uint32 12,)
</pre>
<p>Call a method with file handle argument:</p> 
<pre>$ gdbus call --session \
             --dest org.example.foo \
             --object-path /org/example/foo \
             --method SendFDs \
             1 \
             10 \
             10&lt;file.foo
</pre>
<p>Monitoring all objects on a service:</p> 
<pre>$ gdbus monitor --system --dest org.freedesktop.ConsoleKit
Monitoring signals from all objects owned by org.freedesktop.ConsoleKit
The name org.freedesktop.ConsoleKit is owned by :1.15
/org/freedesktop/ConsoleKit/Session2: org.freedesktop.ConsoleKit.Session.ActiveChanged (false,)
/org/freedesktop/ConsoleKit/Seat1: org.freedesktop.ConsoleKit.Seat.ActiveSessionChanged ('',)
/org/freedesktop/ConsoleKit/Session2: org.freedesktop.ConsoleKit.Session.ActiveChanged (true,)
/org/freedesktop/ConsoleKit/Seat1: org.freedesktop.ConsoleKit.Seat.ActiveSessionChanged ('/org/freedesktop/ConsoleKit/Session2',)
</pre>
<p>Monitoring a single object on a service:</p> 
<pre>$ gdbus monitor --system --dest org.freedesktop.NetworkManager --object-path /org/freedesktop/NetworkManager/AccessPoint/4141
Monitoring signals on object /org/freedesktop/NetworkManager/AccessPoint/4141 owned by org.freedesktop.NetworkManager
The name org.freedesktop.NetworkManager is owned by :1.5
/org/freedesktop/NetworkManager/AccessPoint/4141: org.freedesktop.NetworkManager.AccessPoint.PropertiesChanged ({'Strength': &lt;byte 0x5c&gt;},)
/org/freedesktop/NetworkManager/AccessPoint/4141: org.freedesktop.NetworkManager.AccessPoint.PropertiesChanged ({'Strength': &lt;byte 0x64&gt;},)
/org/freedesktop/NetworkManager/AccessPoint/4141: org.freedesktop.NetworkManager.AccessPoint.PropertiesChanged ({'Strength': &lt;byte 0x5e&gt;},)
/org/freedesktop/NetworkManager/AccessPoint/4141: org.freedesktop.NetworkManager.AccessPoint.PropertiesChanged ({'Strength': &lt;byte 0x64&gt;},)
</pre>
<p>Emitting a signal:</p> 
<pre>$ gdbus emit --session --object-path /foo --signal org.bar.Foo &quot;['foo', 'bar', 'baz']&quot;
</pre>
<p>Emitting a signal to a specific process:</p> 
<pre>$ gdbus emit --session --object-path /bar --signal org.bar.Bar someString --dest :1.42
</pre>
<p>Waiting for a well-known name to be owned on the bus; this will <i>not</i> auto-start the service:</p> 
<pre>$ gdbus wait --session org.bar.SomeName
</pre>
<p>Auto-starting then waiting for a well-known name to be owned on the bus:</p> 
<pre>$ gdbus wait --session --activate org.bar.SomeName
</pre>
<p>Auto-starting a different service, then waiting for a well-known name to be owned on the bus. This is useful in situations where <b>SomeName</b> is not directly activatable:</p> 
<pre>$ gdbus wait --session --activate org.bar.PrerequisiteName org.bar.SomeName
</pre>
<p>Waiting for a well-known name and giving up after 30 seconds. By default, the timeout is disabled; or set <b>--timeout</b> to <b>0</b> to disable it:</p> 
<pre>$ gdbus wait --session --timeout 30 org.bar.SomeName
</pre>
<h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker &lt;https://gitlab.gnome.org/GNOME/glib/issues/new&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dbus-send/">dbus-send</a>(1) &lt;man:<a href="/docs/linux/man/1-dbus-send/">dbus-send</a>(1)&gt;</p>
