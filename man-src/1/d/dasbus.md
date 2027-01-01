---
title: "dasbus(1)"
name: "dasbus"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dasbus/"
description: "dasbus – dasbus"
---

<p>dasbus – dasbus</p>
<p>Dasbus is a DBus library written in Python 3, based on GLib and inspired by pydbus. The code used to be part of the Anaconda Installer &lt;https://github.com/rhinstaller/anaconda&gt; project. It was based on the pydbus &lt;https://github.com/LEW21/pydbus&gt; library, but we replaced it with our own solution because its upstream development stalled. The dasbus library is a result of this effort.</p> <h2>REQUIREMENTS</h2> <ul> <li>Python 3.6+</li> <li>PyGObject 3</li>
</ul><p>You can install PyGObject &lt;https://pygobject.readthedocs.io&gt; provided by your operating system or use PyPI. The system package is usually called <b>python3-gi</b>, <b>python3-gobject</b> or <b>pygobject3</b>. See the instructions &lt;https://pygobject.readthedocs.io/en/latest/getting_started.html&gt; for your platform (only for PyGObject, you don't need cairo or GTK).</p>
<p>The library is known to work with Python 3.8, PyGObject 3.34 and GLib 2.63, but these are not the required minimal versions.</p> <h2>INSTALLATION</h2>
<p>Install the package from PyPI &lt;https://pypi.org/project/dasbus/&gt; or install the package provided by your operating system if available.</p> <h3>Install from PyPI</h3>
<p>Follow the instructions above to install the requirements before you install <b>dasbus</b> with <b>pip</b>. The required dependencies has to be installed manually in this case.</p> 
<pre>pip3 install dasbus
</pre>
<h3>Install on Arch Linux</h3>
<p>Build and install the community package from the Arch User Repository &lt;https://aur.archlinux.org/&gt;. Follow the guidelines &lt;https://wiki.archlinux.org/title/Arch_User_Repository&gt;.</p> 
<pre>git clone https://aur.archlinux.org/python-dasbus.git
cd python-dasbus
makepkg -si
</pre>
<h3>Install on Debian / Ubuntu</h3>
<p>Install the system package on Debian 11+ or Ubuntu 22.04+.</p> 
<pre>sudo apt install python3-dasbus
</pre>
<h3>Install on Fedora / CentOS / RHEL</h3>
<p>Install the system package on Fedora 31+, CentOS Stream 8+ or RHEL 8+.</p> 
<pre>sudo dnf install python3-dasbus
</pre>
<h3>Install on openSUSE</h3>
<p>Install the system package on openSUSE Tumbleweed or openSUSE Leap 15.2+.</p> 
<pre>sudo zypper install python3-dasbus
</pre>
<h3>Development and testing</h3>
<p>Install podman &lt;https://podman.io/&gt; and use the following command to run all tests in a container. It doesn't require any additional dependencies:</p> 
<pre>make container-ci
</pre>
<p>Use the command below to run only the unit tests:</p> 
<pre>make container-ci CI_CMD=&quot;make test&quot;
</pre>
<h3>dasbus vs pydbus</h3>
<p>The dasbus library used to be based on pydbus &lt;https://github.com/LEW21/pydbus&gt;, but it was later reimplemented. We have changed the API and the implementation of the library based on our experience with pydbus. However, it should be possible to modify dasbus classes to work the same way as pydbus classes.</p> <h3>What is new</h3> <ul> <li>Support for asynchronous DBus calls: DBus methods can be called asynchronously.</li> <li>Support for Unix file descriptors: It is possible to send or receive Unix file descriptors.</li> <li>Mapping DBus errors to exceptions: Use Python exceptions to propagate and handle DBus errors. Define your own rules for mapping errors to exceptions and back. See the <b>ErrorMapper</b> class</li> <li>Support for type hints: Use Python type hints from <b>dasbus.typing</b> to define DBus types.</li> <li>Generating XML specifications: Automatically generate XML specifications from Python classes with the <b>dbus_interface</b> decorator.</li> <li>Support for DBus structures: Represent DBus structures (dictionaries of variants) by Python objects. See the <b>DBusData</b> class.</li> <li>Support for groups of DBus objects: Use DBus containers from <b>dasbus.server.container</b> to publish groups of Python objects.</li> <li>Composition over inheritance: The library follows the principle of composition over inheritance. It allows to easily change the default behaviour.</li> <li>Lazy DBus connections: DBus connections are established on demand.</li> <li>Lazy DBus proxies: Attributes of DBus proxies are created on demand.</li>
</ul><h3>What is different</h3> <ul> <li>No context managers: There are no context managers in dasbus. Context managers and event loops don't work very well together.</li> <li>No auto-completion: There is no support for automatic completion of DBus names and paths. We recommend to work with constants defined by classes from <b>dasbus.identifier</b> instead of strings.</li> <li>No unpacking of variants: The dasbus library doesn't unpack variants by default. It means that values received from DBus match the types declared in the XML specification. Use the <b>get_native</b> function to unpack the values.</li> <li>Obtaining proxy objects: Call the <b>get_proxy</b> method to get a proxy of the specified DBus object.</li> <li>No single-interface view: DBus proxies don't support single-interface views. Use the <b>InterfaceProxy</b> class to access a specific interface of a DBus object.</li> <li>Higher priority of standard interfaces: If there is a DBus interface in the XML specification that redefines a member of a standard interface, the DBus proxy will choose a member of the standard interface. Use the <b>InterfaceProxy</b> class to access a specific interface of a DBus object.</li> <li>No support for help: Members of DBus proxies are created lazily, so the build-in <b>help</b> function doesn't return useful information about the DBus interfaces.</li> <li>Watching DBus names: Use <b>a service observer</b> to watch a DBus name.</li> <li>Acquiring DBus names: Call the <b>register_service</b> method to acquire a DBus name.</li> <li>Providing XML specifications: Use the <b>__dbus_xml__</b> attribute to provide the XML specification of a DBus object. Or you can generate it from the code using the <b>dbus_interface</b> decorator.</li> <li>No support for polkit: There is no support for the DBus service <b>org.freedesktop.PolicyKit1</b>.</li>
</ul><h3>What is the same (for now)</h3> <ul> <li>No support for other event loops: Dasbus uses GLib as its backend, so it requires to use the GLib event loop. However, the GLib part of dasbus is separated from the rest of the code, so it shouldn't be too difficult to add support for a different backend. It would be necessary to replace <b>dasbus.typing.Variant</b> and <b>dasbus.typing.VariantType</b> with their abstractions and reorganize the code.</li> <li>No support for org.freedesktop.DBus.ObjectManager: There is no support for object managers, however the <b>DBus containers</b> could be a good starting point.</li>
</ul><h3>Public API</h3> <h3>dasbus.client package</h3> <h3>dasbus.client.handler module</h3> <dl> 
<dt><b>class AbstractClientObjectHandler(message_bus, service_name, object_path)</b></dt> 
<dd>Bases: <b>object</b> <p>The abstract handler of a remote DBus object.</p> </dd>
</dl> <dl> 
<dt><b>create_member(interface_name, member_name)</b></dt> 
<dd>Create a member of the DBus object.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>interface_name</b> -- a name of the interface</li> <li><b>member_name</b> -- a name of the member</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a signal, a method or a property</dd>
</dl>

<dl> 
<dt><b>abstractmethod disconnect_members()</b></dt> 
<dd>Disconnect members of the DBus object. <p>Unsubscribe from DBus signals and disconnect all registered callbacks of the proxy signals.</p> </dd>
</dl>

<dl> 
<dt><b>property object_path</b></dt> 
<dd>DBus object path.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>a DBus path</dd>
</dl>

<dl> 
<dt><b>property service_name</b></dt> 
<dd>DBus service name.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>a DBus name</dd>
</dl>

<dl> 
<dt><b>property specification</b></dt> 
<dd>DBus specification.</dd>
</dl>
<dl> 
<dt><b>class ClientObjectHandler(message_bus, service_name, object_path, error_mapper=None, client=&lt;class 'dasbus.client.handler.GLibClient'&gt;, signal_factory=&lt;class 'dasbus.signal.Signal'&gt;)</b></dt> 
<dd>Bases: <b>AbstractClientObjectHandler</b> <p>The client handler of a DBus object.</p> </dd>
</dl> <dl> 
<dt><b>disconnect_members()</b></dt> 
<dd>Disconnect members of the DBus object.</dd>
</dl>
<dl> 
<dt><b>class GLibClient</b></dt> 
<dd>Bases: <b>object</b> <p>The low-level DBus client library based on GLib.</p> </dd>
</dl> <dl> 
<dt><b>DBUS_TIMEOUT_NONE = 2147483647</b></dt> 

</dl>

<dl> 
<dt><b>classmethod async_call(connection, service_name, object_path, interface_name, method_name, parameters, reply_type, callback, callback_args=(), flags=0, timeout=2147483647)</b></dt> 
<dd>Asynchronously call a DBus method.</dd>
</dl>

<dl> 
<dt><b>classmethod get_remote_error_message(error)</b></dt> 
<dd>Get a message of the remote DBus error.</dd>
</dl>

<dl> 
<dt><b>classmethod get_remote_error_name(error)</b></dt> 
<dd>Get a DBus name of the remote DBus error.</dd>
</dl>

<dl> 
<dt><b>classmethod is_remote_error(error)</b></dt> 
<dd>Is it a remote DBus error?</dd>
</dl>

<dl> 
<dt><b>classmethod is_timeout_error(error)</b></dt> 
<dd>Is it a timeout error?</dd>
</dl>

<dl> 
<dt><b>classmethod subscribe_signal(connection, service_name, object_path, interface_name, signal_name, callback, callback_args=(), flags=0)</b></dt> 
<dd>Subscribe to a signal.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>a callback to unsubscribe</dd>
</dl>

<dl> 
<dt><b>classmethod sync_call(connection, service_name, object_path, interface_name, method_name, parameters, reply_type, flags=0, timeout=2147483647)</b></dt> 
<dd>Synchronously call a DBus method.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>a result of the DBus call</dd>
</dl>
<h3>dasbus.client.observer module</h3> <dl> 
<dt><b>class DBusObserver(message_bus, service_name, monitoring=&lt;class 'dasbus.client.observer.GLibMonitoring'&gt;)</b></dt> 
<dd>Bases: <b>object</b> <p>Base class for DBus observers.</p> <p>This class is recommended to use only to watch the availability of a service on DBus. It doesn't provide any support for accessing objects provided by the service.</p> <p>Usage:</p> </dd>
</dl> 
<pre># Create the observer and connect to its signals.
observer = DBusObserver(SystemBus, &quot;org.freedesktop.NetworkManager&quot;)
def callback1(observer):
    print(&quot;Service is available!&quot;)
def callback2(observer):
    print(&quot;Service is unavailable!&quot;)
observer.service_available.connect(callback1)
observer.service_unavailable.connect(callback2)
# Connect to the service once it is available.
observer.connect_once_available()
# Disconnect the observer.
observer.disconnect()
</pre>

<dl> 
<dt><b>connect_once_available()</b></dt> 
<dd>Connect to the service once it is available. <p>The observer is not connected to the service until it emits the service_available signal.</p> </dd>
</dl>

<dl> 
<dt><b>disconnect()</b></dt> 
<dd>Disconnect from the service. <p>Disconnect from the service if it is connected and stop watching its availability.</p> </dd>
</dl>

<dl> 
<dt><b>property is_service_available</b></dt> 
<dd>The proxy can be accessed.</dd>
</dl>

<dl> 
<dt><b>property service_available</b></dt> 
<dd>Signal that emits when the service is available. <p>Signal emits this class as an argument. You have to call the watch method to activate the signals.</p> </dd>
</dl>

<dl> 
<dt><b>property service_name</b></dt> 
<dd>Returns a DBus name.</dd>
</dl>

<dl> 
<dt><b>property service_unavailable</b></dt> 
<dd>Signal that emits when the service is unavailable. <p>Signal emits this class as an argument. You have to call the watch method to activate the signals.</p> </dd>
</dl>
<dl> 
<dt><b>exception DBusObserverError</b></dt> 
<dd>Bases: <b>Exception</b> <p>Exception class for the DBus observers.</p> </dd>
</dl><dl> 
<dt><b>class GLibMonitoring</b></dt> 
<dd>Bases: <b>object</b> <p>The low-level DBus monitoring library based on GLib.</p> </dd>
</dl> <dl> 
<dt><b>classmethod watch_name(connection, name, flags=0, name_appeared=None, name_vanished=None)</b></dt> 
<dd>Watch a service name on the DBus connection.</dd>
</dl>
<h3>dasbus.client.property module</h3> <dl> 
<dt><b>class PropertyProxy(getter, setter)</b></dt> 
<dd>Bases: <b>object</b> <p>Proxy of a remote DBus property.</p> <p>It can be used to define instance attributes.</p> </dd>
</dl> <dl> 
<dt><b>get()</b></dt> 
<dd>Get the value of the DBus property.</dd>
</dl>

<dl> 
<dt><b>set(value)</b></dt> 
<dd>Set the value of the DBus property.</dd>
</dl>
<h3>dasbus.client.proxy module</h3> <dl> 
<dt><b>class AbstractObjectProxy(message_bus, service_name, object_path, handler_factory=&lt;class 'dasbus.client.handler.ClientObjectHandler'&gt;, **handler_arguments)</b></dt> 
<dd>Bases: <b>object</b> <p>Abstract proxy of a remote DBus object.</p> </dd>
</dl><dl> 
<dt><b>class InterfaceProxy(message_bus, service_name, object_path, interface_name, *args, **kwargs)</b></dt> 
<dd>Bases: <b>AbstractObjectProxy</b> <p>Proxy of a remote DBus interface.</p> </dd>
</dl><dl> 
<dt><b>class ObjectProxy(*args, **kwargs)</b></dt> 
<dd>Bases: <b>AbstractObjectProxy</b> <p>Proxy of a remote DBus object.</p> </dd>
</dl><dl> 
<dt><b>disconnect_proxy(proxy)</b></dt> 
<dd>Disconnect the DBus proxy from the remote object.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>proxy</b> -- a DBus proxy</dd>
</dl>
<dl> 
<dt><b>get_object_path(proxy)</b></dt> 
<dd>Get an object path of the remote DBus object.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>proxy</b> -- a DBus proxy</dd> 
<dt><b>Returns</b></dt> 
<dd>a DBus path</dd>
</dl>
<h3>dasbus.server package</h3> <h3>dasbus.server.container module</h3> <dl> 
<dt><b>class DBusContainer(message_bus, namespace, basename=None)</b></dt> 
<dd>Bases: <b>object</b> <p>The container of DBus objects.</p> <p>A DBus container should be used to dynamically publish Publishable objects within the same namespace. It generates a unique DBus path for each object. It is able to resolve a DBus path into an object and an object into a DBus path.</p> <p>Example:</p> </dd>
</dl> 
<pre># Create a container of tasks.
container = DBusContainer(
    namespace=(&quot;my&quot;, &quot;project&quot;),
    basename=&quot;Task&quot;,
    message_bus=DBus
)
# Publish a task.
path = container.to_object_path(MyTask())
# Resolve an object path into a task.
task = container.from_object_path(path)
</pre>

<dl> 
<dt><b>from_object_path(object_path: ObjPath)</b></dt> 
<dd>Convert a DBus path to a published object. <p>If no published object is found for the given DBus path, raise DBusContainerError.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>object_path</b> -- a DBus path</dd> 
<dt><b>Returns</b></dt> 
<dd>a published object</dd>
</dl>

<dl> 
<dt><b>from_object_path_list(object_paths: List[ObjPath])</b></dt> 
<dd>Convert DBus paths to published objects.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>object_paths</b> -- a list of DBus paths</dd> 
<dt><b>Returns</b></dt> 
<dd>a list of published objects</dd>
</dl>

<dl> 
<dt><b>set_namespace(namespace)</b></dt> 
<dd>Set the namespace. <p>All DBus objects from the container should use the same namespace, so the namespace should be set up before any of the DBus objects are published.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>namespace</b> -- a sequence of names</dd>
</dl>

<dl> 
<dt><b>to_object_path(obj) -&gt; ObjPath</b></dt> 
<dd>Convert a publishable object to a DBus path. <p>If no DBus path is found for the given object, publish the object on the container message bus with a unique DBus path generated from the container namespace.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>obj</b> -- a publishable object</dd> 
<dt><b>Returns</b></dt> 
<dd>a DBus path</dd>
</dl>

<dl> 
<dt><b>to_object_path_list(objects) -&gt; List[ObjPath]</b></dt> 
<dd>Convert publishable objects to DBus paths.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>objects</b> -- a list of publishable objects</dd> 
<dt><b>Returns</b></dt> 
<dd>a list of DBus paths</dd>
</dl>
<dl> 
<dt><b>exception DBusContainerError</b></dt> 
<dd>Bases: <b>Exception</b> <p>General exception for DBus container errors.</p> </dd>
</dl><h3>dasbus.server.handler module</h3> <dl> 
<dt><b>class AbstractServerObjectHandler(message_bus, object_path, obj)</b></dt> 
<dd>Bases: <b>object</b> <p>The abstract handler of a published object.</p> </dd>
</dl> <dl> 
<dt><b>abstractmethod connect_object()</b></dt> 
<dd>Connect the object to DBus. <p>Handle emitted signals of the object with the _emit_signal method and handle incoming DBus calls with the _handle_call method.</p> </dd>
</dl>

<dl> 
<dt><b>abstractmethod disconnect_object()</b></dt> 
<dd>Disconnect the object from DBus. <p>Unregister the object and disconnect all signals.</p> </dd>
</dl>

<dl> 
<dt><b>property specification</b></dt> 
<dd>DBus specification.</dd>
</dl>
<dl> 
<dt><b>class GLibServer</b></dt> 
<dd>Bases: <b>object</b> <p>The low-level DBus server library based on GLib.</p> </dd>
</dl> <dl> 
<dt><b>classmethod emit_signal(connection, object_path, interface_name, signal_name, parameters, destination=None)</b></dt> 
<dd>Emit a DBus signal.</dd>
</dl>

<dl> 
<dt><b>classmethod get_call_info(invocation)</b></dt> 
<dd>Get information about the DBus call. <p>Supported items:</p> </dd>
</dl> <p>sender str: The bus name that invoked the method</p><p>There can be more supported items in the future.</p> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>invocation</b> -- an invocation of a DBus call</dd> 
<dt><b>Returns</b></dt> 
<dd>a dictionary of information about the DBus call</dd>
</dl>

<dl> 
<dt><b>classmethod register_object(connection, object_path, object_xml, callback, callback_args=())</b></dt> 
<dd>Register an object on DBus.</dd>
</dl>

<dl> 
<dt><b>classmethod set_call_error(invocation, error_name, error_message)</b></dt> 
<dd>Set the error of the DBus call.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>invocation</b> -- an invocation of a DBus call</li> <li><b>error_name</b> -- a DBus name of the error</li> <li><b>error_message</b> -- an error message</li>
</ul>

<dl> 
<dt><b>classmethod set_call_reply(invocation, out_type, out_value)</b></dt> 
<dd>Set the reply of the DBus call.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>invocation</b> -- an invocation of a DBus call</li> <li><b>out_type</b> -- a type of the reply</li> <li><b>out_value</b> -- a value of the reply</li>
</ul>
<dl> 
<dt><b>class ServerObjectHandler(message_bus, object_path, obj, error_mapper=None, server=&lt;class 'dasbus.server.handler.GLibServer'&gt;, signal_factory=&lt;class 'dasbus.signal.Signal'&gt;)</b></dt> 
<dd>Bases: <b>AbstractServerObjectHandler</b> <p>The handler of an object published on DBus.</p> </dd>
</dl> <dl> 
<dt><b>connect_object()</b></dt> 
<dd>Connect the object to DBus.</dd>
</dl>

<dl> 
<dt><b>disconnect_object()</b></dt> 
<dd>Disconnect the object from DBus.</dd>
</dl>
<h3>dasbus.server.interface module</h3> <dl> 
<dt><b>accepts_additional_arguments(method)</b></dt> 
<dd>Decorator for accepting extra arguments in a DBus method. <p>The decorator allows the server object handler to propagate additional information about the DBus call into the decorated method.</p> <p>Use a dictionary of keyword arguments:</p> </dd>
</dl> 
<pre>@accepts_additional_arguments
def Method(x: Int, y: Str, **info):
    pass
</pre>
<p>Or use keyword only parameters:</p> 
<pre>@accepts_additional_arguments
def Method(x: Int, y: Str, *, call_info):
    pass
</pre>
<p>At this moment, the library provides only the call_info argument generated by GLibServer.get_call_info, but the additional arguments can be customized in the _get_additional_arguments method of the server object handler.</p> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>method</b> -- a DBus method</dd> 
<dt><b>Returns</b></dt> 
<dd>a DBus method with a flag</dd>
</dl>
<dl> 
<dt><b>are_additional_arguments_supported(method)</b></dt> 
<dd>Does the given DBus method accept additional arguments?</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>method</b> -- a DBus method</dd> 
<dt><b>Returns</b></dt> 
<dd>True or False</dd>
</dl>
<dl> 
<dt><b>dbus_class(cls)</b></dt> 
<dd>DBus class. <p>A new DBus class can be defined as:</p> </dd>
</dl> 
<pre>@dbus_class
class Class(Interface):
    ...
</pre>
<p>DBus class can implement DBus interfaces, but it cannot define a new interface.</p>
<p>The DBus XML specification will be generated from implemented interfaces (inherited) and it will be accessible as:</p> 
<pre>Class.__dbus_xml__
</pre>
<dl> 
<dt><b>dbus_interface(interface_name, namespace=())</b></dt> 
<dd>DBus interface. <p>A new DBus interface can be defined as:</p> </dd>
</dl> 
<pre>@dbus_interface
class Interface():
    ...
</pre>
<p>The interface will be generated from the given class cls with a name interface_name and added to the DBus XML specification of the class.</p>
<p>The XML specification is accessible as: .. code-block:: python</p> <p>Interface.__dbus_xml__</p><p>It is conventional for member names on DBus to consist of capitalized words with no punctuation. The generator of the XML specification enforces this convention to prevent unintended changes in the specification. You can provide the XML specification yourself, or override the generator class to work around these constraints.</p> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>interface_name</b> -- a DBus name of the interface</li> <li><b>namespace</b> -- a sequence of strings</li>
</ul>
<dl> 
<dt><b>class dbus_signal(definition=None, factory=&lt;class 'dasbus.signal.Signal'&gt;)</b></dt> 
<dd>Bases: <b>object</b> <p>DBus signal.</p> <p>Can be used as:</p> </dd>
</dl> 
<pre>Signal = dbus_signal()
</pre>
<p>Or as a method decorator:</p> 
<pre>@dbus_signal
def Signal(x: Int, y: Double):
    pass
</pre>
<p>Signal is defined by the type hints of a decorated method. This method is accessible as: signal.definition</p>
<p>If the signal is not defined by a method, it is expected to have no arguments and signal.definition is equal to None.</p><dl> 
<dt><b>get_xml(obj)</b></dt> 
<dd>Return XML specification of an object.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>obj</b> -- an object decorated with @dbus_interface or @dbus_class</dd> 
<dt><b>Returns</b></dt> 
<dd>a string with XML specification</dd>
</dl>
<h3>dasbus.server.property module</h3> <dl> 
<dt><b>exception PropertiesException</b></dt> 
<dd>Bases: <b>Exception</b> <p>Exception for DBus properties.</p> </dd>
</dl><dl> 
<dt><b>class PropertiesInterface</b></dt> 
<dd>Bases: <b>object</b> <p>Standard DBus interface org.freedesktop.DBus.Properties.</p> <p>DBus objects don't have to inherit this class, because the DBus library provides support for this interface by default. This class only extends this support.</p> <p>Report the changed property:</p> </dd>
</dl> 
<pre>self.report_changed_property('X')
</pre>
<p>Emit all changes when the method is done:</p> 
<pre>@emits_properties_changed
def SetX(x: Int):
    self.set_x(x)
</pre>

<dl> 
<dt><b>PropertiesChanged</b></dt> 
<dd>DBus signal. <p>Can be used as:</p> </dd>
</dl> 
<pre>Signal = dbus_signal()
</pre>
<p>Or as a method decorator:</p> 
<pre>@dbus_signal
def Signal(x: Int, y: Double):
    pass
</pre>
<p>Signal is defined by the type hints of a decorated method. This method is accessible as: signal.definition</p>
<p>If the signal is not defined by a method, it is expected to have no arguments and signal.definition is equal to None.</p>

<dl> 
<dt><b>flush_changes()</b></dt> 
<dd>Flush properties changes.</dd>
</dl>

<dl> 
<dt><b>report_changed_property(property_name)</b></dt> 
<dd>Reports changed DBus property.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>property_name</b> -- a name of a DBus property</dd>
</dl>
<dl> 
<dt><b>emits_properties_changed(method)</b></dt> 
<dd>Decorator for emitting properties changes. <p>The decorated method has to be a member of a class that inherits PropertiesInterface.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>method</b> -- a DBus method of a class that inherits PropertiesInterface</dd> 
<dt><b>Returns</b></dt> 
<dd>a wrapper of a DBus method that emits PropertiesChanged</dd>
</dl>
<h3>dasbus.server.publishable module</h3> <dl> 
<dt><b>class Publishable</b></dt> 
<dd>Bases: <b>object</b> <p>Abstract class for Python objects that can be published on DBus.</p> <p>Example:</p> </dd>
</dl> 
<pre># Define a publishable class.
class MyObject(Publishable):
    def for_publication(self):
        return MyDBusInterface(self)
# Create a publishable object.
my_object = MyObject()
# Publish the object on DBus.
DBus.publish_object(&quot;/org/project/x&quot;, my_object.for_publication())
</pre>

<dl> 
<dt><b>abstractmethod for_publication()</b></dt> 
<dd>Return a DBus representation of this object.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>an instance of @dbus_interface or @dbus_class</dd>
</dl>
<h3>dasbus.server.template module</h3> <dl> 
<dt><b>class BasicInterfaceTemplate(implementation)</b></dt> 
<dd>Bases: <b>object</b> <p>Basic template for a DBus interface.</p> <p>This template uses a software design pattern called proxy.</p> <p>This class provides a recommended way how to define DBus interfaces and create publishable DBus objects. The class that defines a DBus interface should inherit this class and be decorated with @dbus_class or @dbus_interface decorator. The implementation of this interface will be provided by a separate object called implementation. Therefore the methods of this class should call the methods of the implementation, the signals should be connected to the signals of the implementation and the getters and setters of properties should access the properties of the implementation.</p> </dd>
</dl> 
<pre>@dbus_interface(&quot;org.myproject.X&quot;)
class InterfaceX(BasicInterfaceTemplate):
    def DoSomething(self) -&gt; Str:
        return self.implementation.do_something()
class X(object):
    def do_something(self):
        return &quot;Done!&quot;
x = X()
i = InterfaceX(x)
DBus.publish_object(&quot;/org/myproject/X&quot;, i)
</pre>

<dl> 
<dt><b>connect_signals()</b></dt> 
<dd>Interconnect the signals. <p>You should connect the emit methods of the interface signals to the signals of the implementation. Every time the implementation emits a signal, this interface reemits the signal on DBus.</p> </dd>
</dl>

<dl> 
<dt><b>property implementation</b></dt> 
<dd>Return the implementation of this interface.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>an implementation</dd>
</dl>
<dl> 
<dt><b>class InterfaceTemplate(implementation)</b></dt> 
<dd>Bases: <b>BasicInterfaceTemplate</b>, <b>PropertiesInterface</b> <p>Template for a DBus interface.</p> <p>The interface provides the support for the standard interface org.freedesktop.DBus.Properties.</p> <p>Usage:</p> </dd>
</dl> 
<pre>def connect_signals(self):
    super().connect_signals()
    self.implementation.module_properties_changed.connect(
        self.flush_changes
    )
    self.watch_property(&quot;X&quot;, self.implementation.x_changed)
@property
def X(self, x) -&gt; Int:
    return self.implementation.x
@emits_properties_changed
def SetX(self, x: Int):
    self.implementation.set_x(x)
</pre>

<dl> 
<dt><b>watch_property(property_name, signal)</b></dt> 
<dd>Watch a DBus property. <p>Report a change when the property is changed.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>property_name</b> -- a name of a DBus property</li> <li><b>signal</b> -- a signal that emits when the property is changed</li>
</ul>
<h3>dasbus.connection module</h3> <dl> 
<dt><b>class AddressedMessageBus(address, *args, **kwargs)</b></dt> 
<dd>Bases: <b>MessageBus</b> <p>Representation of a connection for the specified address.</p> </dd>
</dl> <dl> 
<dt><b>property address</b></dt> 
<dd>The bus address.</dd>
</dl>
<dl> 
<dt><b>class GLibConnection</b></dt> 
<dd>Bases: <b>object</b> <p>The low-level DBus connection library based on GLib.</p> </dd>
</dl> <dl> 
<dt><b>DEFAULT_FLAGS = 9</b></dt> 

</dl>

<dl> 
<dt><b>static get_addressed_bus_connection(bus_address, flags=&lt;DBusConnectionFlags.AUTHENTICATION_CLIENT|MESSAGE_BUS_CONNECTION: 9&gt;, observer=None, cancellable=None)</b></dt> 
<dd>Get a connection to a bus at the specified address.</dd>
</dl>

<dl> 
<dt><b>static get_session_bus_connection(cancellable=None)</b></dt> 
<dd>Get a session bus connection.</dd>
</dl>

<dl> 
<dt><b>static get_system_bus_connection(cancellable=None)</b></dt> 
<dd>Get a system bus connection.</dd>
</dl>
<dl> 
<dt><b>class MessageBus(error_mapper=None, provider=&lt;class 'dasbus.connection.GLibConnection'&gt;)</b></dt> 
<dd>Bases: <b>AbstractMessageBus</b> <p>Representation of a message bus based on D-Bus.</p> </dd>
</dl> <dl> 
<dt><b>property connection</b></dt> 
<dd>The DBus connection.</dd>
</dl>

<dl> 
<dt><b>disconnect()</b></dt> 
<dd>Disconnect from DBus.</dd>
</dl>

<dl> 
<dt><b>get_proxy(service_name, object_path, interface_name=None, proxy_factory=None, **proxy_arguments)</b></dt> 
<dd>Returns a proxy of a remote DBus object. <p>If the proxy factory is not specified, we will use a default one. If the interface name is set, we will choose InterfaceProxy, otherwise ObjectProxy.</p> <p>If the interface name is set, we will add it to the additional arguments for the proxy factory.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>service_name</b> -- a DBus name of a service</li> <li><b>object_path</b> -- a DBus path of an object</li> <li><b>interface_name</b> -- a DBus name of an interface or None</li> <li><b>proxy_factory</b> -- a factory of a DBus object proxy</li> <li><b>proxy_arguments</b> -- additional arguments for the proxy factory</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a proxy object</dd>
</dl>

<dl> 
<dt><b>property proxy</b></dt> 
<dd>The proxy of DBus.</dd>
</dl>

<dl> 
<dt><b>publish_object(object_path, obj, server_factory=&lt;class 'dasbus.server.handler.ServerObjectHandler'&gt;, **server_arguments)</b></dt> 
<dd>Publish an object on DBus.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>object_path</b> -- a DBus path of an object</li> <li><b>obj</b> -- an instance of @dbus_interface or @dbus_class</li> <li><b>server_factory</b> -- a factory of a DBus server object handler</li> <li><b>server_arguments</b> -- additional arguments for the server factory</li>
</ul>

<dl> 
<dt><b>register_service(service_name, flags=1)</b></dt> 
<dd>Register a service on DBus.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>service_name</b> -- a DBus name of a service</li> <li><b>flags</b> -- the flags argument of the RequestName DBus method</li>
</ul>

<dl> 
<dt><b>unpublish_object(object_path)</b></dt> 

</dl>

<dl> 
<dt><b>unregister_service(object_path)</b></dt> 

</dl>
<dl> 
<dt><b>class SessionMessageBus(error_mapper=None, provider=&lt;class 'dasbus.connection.GLibConnection'&gt;)</b></dt> 
<dd>Bases: <b>MessageBus</b> <p>Representation of a session bus connection.</p> </dd>
</dl><dl> 
<dt><b>class SystemMessageBus(error_mapper=None, provider=&lt;class 'dasbus.connection.GLibConnection'&gt;)</b></dt> 
<dd>Bases: <b>MessageBus</b> <p>Representation of a system bus connection.</p> </dd>
</dl><h3>dasbus.constants module</h3> <h3>dasbus.error module</h3> <dl> 
<dt><b>class AbstractErrorRule</b></dt> 
<dd>Bases: <b>object</b> <p>Abstract rule for mapping a Python exception to a DBus error.</p> </dd>
</dl> <dl> 
<dt><b>abstractmethod get_name(exception_type)</b></dt> 
<dd>Get a DBus name for the given exception type.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>exception_type</b> -- a type of the Python error</dd> 
<dt><b>Returns</b></dt> 
<dd>a name of the DBus error</dd>
</dl>

<dl> 
<dt><b>abstractmethod get_type(error_name)</b></dt> 
<dd>Get an exception type of the given DBus error. <p>param error_name: a name of the DBus error :return: a type of the Python error</p> </dd>
</dl>

<dl> 
<dt><b>abstractmethod match_name(error_name)</b></dt> 
<dd>Is this rule matching the given DBus error?</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>error_name</b> -- a name of the DBus error</dd> 
<dt><b>Returns</b></dt> 
<dd>True or False</dd>
</dl>

<dl> 
<dt><b>abstractmethod match_type(exception_type)</b></dt> 
<dd>Is this rule matching the given exception type?</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>exception_type</b> -- a type of the Python error</dd> 
<dt><b>Returns</b></dt> 
<dd>True or False</dd>
</dl>
<dl> 
<dt><b>exception DBusError</b></dt> 
<dd>Bases: <b>Exception</b> <p>A default DBus error.</p> </dd>
</dl><dl> 
<dt><b>class DefaultErrorRule(default_type, default_namespace)</b></dt> 
<dd>Bases: <b>AbstractErrorRule</b> <p>Default rule for mapping a Python exception to a DBus error.</p> </dd>
</dl> <dl> 
<dt><b>get_name(exception_type)</b></dt> 
<dd>Get a DBus name for the given exception type.</dd>
</dl>

<dl> 
<dt><b>get_type(error_name)</b></dt> 
<dd>Get an exception type of the given DBus error.</dd>
</dl>

<dl> 
<dt><b>match_name(error_name)</b></dt> 
<dd>Is this rule matching the given DBus error?</dd>
</dl>

<dl> 
<dt><b>match_type(exception_type)</b></dt> 
<dd>Is this rule matching the given exception type?</dd>
</dl>
<dl> 
<dt><b>class ErrorMapper</b></dt> 
<dd>Bases: <b>object</b> <p>Class for mapping Python exceptions to DBus errors.</p> </dd>
</dl> <dl> 
<dt><b>add_rule(rule: AbstractErrorRule)</b></dt> 
<dd>Add a rule to the error mapper. <p>The new rule will have a higher priority than the rules already contained in the error mapper.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>rule</b> (<i>an instance</i><i> of </i><i>AbstractErrorRule</i>) -- an error rule</dd>
</dl>

<dl> 
<dt><b>get_error_name(exception_type)</b></dt> 
<dd>Get a DBus name of the Python exception. <p>Try to find a matching rule in the error mapper. If a rule matches the given exception type, use the rule to get the name of the DBus error.</p> <p>The rules in the error mapper are processed in the reversed order to respect the priority of the rules.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>exception_type</b> (<i>a subclass</i><i> of </i><i>Exception</i>) -- a type of the Python error</dd> 
<dt><b>Returns</b></dt> 
<dd>a name of the DBus error</dd> 
<dt><b>Raises</b></dt> 
<dd><b>LookupError</b> -- if no name is found</dd>
</dl>

<dl> 
<dt><b>get_exception_type(error_name)</b></dt> 
<dd>Get a Python exception type of the DBus error. <p>Try to find a matching rule in the error mapper. If a rule matches the given name of a DBus error, use the rule to get the type of a Python exception.</p> <p>The rules in the error mapper are processed in the reversed order to respect the priority of the rules.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>error_name</b> -- a name of the DBus error</dd> 
<dt><b>Returns</b></dt> 
<dd>a type of the Python exception</dd> 
<dt><b>Return type</b></dt> 
<dd>a subclass of Exception</dd> 
<dt><b>Raises</b></dt> 
<dd><b>LookupError</b> -- if no type is found</dd>
</dl>

<dl> 
<dt><b>reset_rules()</b></dt> 
<dd>Reset rules in the error mapper. <p>Reset the error rules to the initial state. All rules will be replaced with the default ones.</p> </dd>
</dl>
<dl> 
<dt><b>class ErrorRule(exception_type, error_name)</b></dt> 
<dd>Bases: <b>AbstractErrorRule</b> <p>Rule for mapping a Python exception to a DBus error.</p> </dd>
</dl> <dl> 
<dt><b>get_name(exception_type)</b></dt> 
<dd>Get a DBus name for the given exception type.</dd>
</dl>

<dl> 
<dt><b>get_type(error_name)</b></dt> 
<dd>Get an exception type of the given DBus error.</dd>
</dl>

<dl> 
<dt><b>match_name(error_name)</b></dt> 
<dd>Is this rule matching the given DBus error?</dd>
</dl>

<dl> 
<dt><b>match_type(exception_type)</b></dt> 
<dd>Is this rule matching the given exception type?</dd>
</dl>
<dl> 
<dt><b>get_error_decorator(error_mapper)</b></dt> 
<dd>Generate a decorator for DBus errors. <p>Create a function for decorating Python exception classes. The decorator will add a new rule to the given error mapper that will map the class to the specified error name.</p> <p>Definition of the decorator:</p> </dd>
</dl> 
<pre>decorator(error_name, namespace=())
</pre>
<p>The decorator accepts a name of the DBus error and optionally a namespace of the DBus name. The namespace will be used as a prefix of the DBus name.</p>
<p>Usage:</p> 
<pre># Create an error mapper.
error_mapper = ErrorMapper()
# Create a decorator for DBus errors and use it to map
# the class ExampleError to the name my.example.Error.
dbus_error = create_error_decorator(error_mapper)
@dbus_error(&quot;my.example.Error&quot;)
class ExampleError(DBusError):
    pass
</pre>

<dl> 
<dt><b>Parameters</b></dt> 
<dd><b>error_mapper</b> -- an error mapper</dd> 
<dt><b>Returns</b></dt> 
<dd>a decorator</dd>
</dl>
<h3>dasbus.identifier module</h3> <dl> 
<dt><b>class DBusInterfaceIdentifier(namespace, basename=None, interface_version=None)</b></dt> 
<dd>Bases: <b>DBusBaseIdentifier</b> <p>Identifier of a DBus interface.</p> </dd>
</dl> <dl> 
<dt><b>property interface_name</b></dt> 
<dd>Full name of the DBus interface.</dd>
</dl>
<dl> 
<dt><b>class DBusObjectIdentifier(namespace, basename=None, interface_version=None, object_version=None)</b></dt> 
<dd>Bases: <b>DBusInterfaceIdentifier</b> <p>Identifier of a DBus object.</p> </dd>
</dl> <dl> 
<dt><b>property object_path</b></dt> 
<dd>Full path of the DBus object.</dd>
</dl>
<dl> 
<dt><b>class DBusServiceIdentifier(message_bus, namespace, basename=None, interface_version=None, object_version=None, service_version=None)</b></dt> 
<dd>Bases: <b>DBusObjectIdentifier</b> <p>Identifier of a DBus service.</p> </dd>
</dl> <dl> 
<dt><b>get_proxy(object_path=None, interface_name=None, **bus_arguments)</b></dt> 
<dd>Returns a proxy of the DBus object. <p>If no object path is specified, we will use the object path of this DBus service.</p> <p>If no interface name is specified, we will use none and create a proxy from all interfaces of the DBus object.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>object_path</b> -- an object identifier or a DBus path or None</li> <li><b>interface_name</b> -- an interface identifier or a DBus name or None</li> <li><b>bus_arguments</b> -- additional arguments for the message bus</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a proxy object</dd>
</dl>

<dl> 
<dt><b>property message_bus</b></dt> 
<dd>Message bus of the DBus service.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>a message bus</dd> 
<dt><b>Return type</b></dt> 
<dd>an instance of the MessageBus class</dd>
</dl>

<dl> 
<dt><b>property service_name</b></dt> 
<dd>Full name of a DBus service.</dd>
</dl>
<h3>dasbus.loop module</h3> <dl> 
<dt><b>class AbstractEventLoop</b></dt> 
<dd>Bases: <b>object</b> <p>The abstract representation of the event loop.</p> <p>It is necessary to run the event loop to handle emitted DBus signals or incoming DBus calls (in the DBus service).</p> <p>Example:</p> </dd>
</dl> 
<pre># Create the event loop.
loop = EventLoop()
# Start the event loop.
loop.run()
# Run loop.quit() to stop.
</pre>

<dl> 
<dt><b>abstractmethod quit()</b></dt> 
<dd>Stop the event loop.</dd>
</dl>

<dl> 
<dt><b>abstractmethod run()</b></dt> 
<dd>Start the event loop.</dd>
</dl>
<dl> 
<dt><b>class EventLoop</b></dt> 
<dd>Bases: <b>AbstractEventLoop</b> <p>The representation of the event loop.</p> </dd>
</dl> <dl> 
<dt><b>quit()</b></dt> 
<dd>Stop the event loop.</dd>
</dl>

<dl> 
<dt><b>run()</b></dt> 
<dd>Start the event loop.</dd>
</dl>
<h3>dasbus.namespace module</h3> <dl> 
<dt><b>get_dbus_name(*namespace)</b></dt> 
<dd>Create a DBus name from the given names.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>namespace</b> -- a sequence of names</dd> 
<dt><b>Returns</b></dt> 
<dd>a DBus name</dd>
</dl>
<dl> 
<dt><b>get_dbus_path(*namespace)</b></dt> 
<dd>Create a DBus path from the given names.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>namespace</b> -- a sequence of names</dd> 
<dt><b>Returns</b></dt> 
<dd>a DBus path</dd>
</dl>
<dl> 
<dt><b>get_namespace_from_name(name)</b></dt> 
<dd>Return a namespace of the DBus name.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>name</b> -- a DBus name</dd> 
<dt><b>Returns</b></dt> 
<dd>a sequence of names</dd>
</dl>
<h3>dasbus.signal module</h3> <dl> 
<dt><b>class Signal</b></dt> 
<dd>Bases: <b>object</b> <p>Default representation of a signal.</p> </dd>
</dl> <dl> 
<dt><b>connect(callback)</b></dt> 
<dd>Connect to a signal.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>callback</b> -- a function to register</dd>
</dl>

<dl> 
<dt><b>disconnect(callback=None)</b></dt> 
<dd>Disconnect from a signal. <p>If no callback is specified, then all functions will be unregistered from the signal.</p> <p>If the specified callback isn't registered, do nothing.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>callback</b> -- a function to unregister or None</dd>
</dl>

<dl> 
<dt><b>emit(*args, **kwargs)</b></dt> 
<dd>Emit a signal with the given arguments.</dd>
</dl>
<h3>dasbus.specification module</h3> <dl> 
<dt><b>class DBusSpecification</b></dt> 
<dd>Bases: <b>object</b> <p>DBus XML specification.</p> </dd>
</dl> <dl> 
<dt><b>ACCESS_READ = 'read'</b></dt> 

</dl>

<dl> 
<dt><b>ACCESS_READWRITE = 'readwrite'</b></dt> 

</dl>

<dl> 
<dt><b>ACCESS_WRITE = 'write'</b></dt> 

</dl>

<dl> 
<dt><b>DIRECTION_IN = 'in'</b></dt> 

</dl>

<dl> 
<dt><b>DIRECTION_OUT = 'out'</b></dt> 

</dl>

<dl> 
<dt><b>class Method(name, interface_name, in_type, out_type)</b></dt> 
<dd>Bases: <b>tuple</b></dd>
</dl> <dl> 
<dt><b>in_type</b></dt> 
<dd>Alias for field number 2</dd>
</dl>

<dl> 
<dt><b>interface_name</b></dt> 
<dd>Alias for field number 1</dd>
</dl>

<dl> 
<dt><b>name</b></dt> 
<dd>Alias for field number 0</dd>
</dl>

<dl> 
<dt><b>out_type</b></dt> 
<dd>Alias for field number 3</dd>
</dl>

<dl> 
<dt><b>class Property(name, interface_name, readable, writable, type)</b></dt> 
<dd>Bases: <b>tuple</b></dd>
</dl> <dl> 
<dt><b>interface_name</b></dt> 
<dd>Alias for field number 1</dd>
</dl>

<dl> 
<dt><b>name</b></dt> 
<dd>Alias for field number 0</dd>
</dl>

<dl> 
<dt><b>readable</b></dt> 
<dd>Alias for field number 2</dd>
</dl>

<dl> 
<dt><b>type</b></dt> 
<dd>Alias for field number 4</dd>
</dl>

<dl> 
<dt><b>writable</b></dt> 
<dd>Alias for field number 3</dd>
</dl>

<dl> 
<dt><b>RETURN_PARAMETER = 'return'</b></dt> 

</dl>

<dl> 
<dt><b>STANDARD_INTERFACES = '\n &lt;node&gt;\n &lt;interface name=&quot;org.freedesktop.DBus.Introspectable&quot;&gt;\n &lt;method name=&quot;Introspect&quot;&gt;\n &lt;arg type=&quot;s&quot; name=&quot;xml_data&quot; direction=&quot;out&quot;/&gt;\n &lt;/method&gt;\n &lt;/interface&gt;\n &lt;interface name=&quot;org.freedesktop.DBus.Peer&quot;&gt;\n &lt;method name=&quot;Ping&quot;/&gt;\n &lt;method name=&quot;GetMachineId&quot;&gt;\n &lt;arg type=&quot;s&quot; name=&quot;machine_uuid&quot; direction=&quot;out&quot;/&gt;\n &lt;/method&gt;\n &lt;/interface&gt;\n &lt;interface name=&quot;org.freedesktop.DBus.Properties&quot;&gt;\n &lt;method name=&quot;Get&quot;&gt;\n &lt;arg type=&quot;s&quot; name=&quot;interface_name&quot; direction=&quot;in&quot;/&gt;\n &lt;arg type=&quot;s&quot; name=&quot;property_name&quot; direction=&quot;in&quot;/&gt;\n &lt;arg type=&quot;v&quot; name=&quot;value&quot; direction=&quot;out&quot;/&gt;\n &lt;/method&gt;\n &lt;method name=&quot;GetAll&quot;&gt;\n &lt;arg type=&quot;s&quot; name=&quot;interface_name&quot; direction=&quot;in&quot;/&gt;\n &lt;arg type=&quot;a{sv}&quot; name=&quot;properties&quot; direction=&quot;out&quot;/&gt;\n &lt;/method&gt;\n &lt;method name=&quot;Set&quot;&gt;\n &lt;arg type=&quot;s&quot; name=&quot;interface_name&quot; direction=&quot;in&quot;/&gt;\n &lt;arg type=&quot;s&quot; name=&quot;property_name&quot; direction=&quot;in&quot;/&gt;\n &lt;arg type=&quot;v&quot; name=&quot;value&quot; direction=&quot;in&quot;/&gt;\n &lt;/method&gt;\n &lt;signal name=&quot;PropertiesChanged&quot;&gt;\n &lt;arg type=&quot;s&quot; name=&quot;interface_name&quot;/&gt;\n &lt;arg type=&quot;a{sv}&quot; name=&quot;changed_properties&quot;/&gt;\n &lt;arg type=&quot;as&quot; name=&quot;invalidated_properties&quot;/&gt;\n &lt;/signal&gt;\n &lt;/interface&gt;\n &lt;/node&gt;\n '</b></dt> 

</dl>

<dl> 
<dt><b>class Signal(name, interface_name, type)</b></dt> 
<dd>Bases: <b>tuple</b></dd>
</dl> <dl> 
<dt><b>interface_name</b></dt> 
<dd>Alias for field number 1</dd>
</dl>

<dl> 
<dt><b>name</b></dt> 
<dd>Alias for field number 0</dd>
</dl>

<dl> 
<dt><b>type</b></dt> 
<dd>Alias for field number 2</dd>
</dl>

<dl> 
<dt><b>add_member(member)</b></dt> 
<dd>Add a member of a DBus interface.</dd>
</dl>

<dl> 
<dt><b>classmethod from_xml(xml)</b></dt> 
<dd>Return a DBus specification for the given XML.</dd>
</dl>

<dl> 
<dt><b>get_member(interface_name, member_name)</b></dt> 
<dd>Get a member of a DBus interface.</dd>
</dl>

<dl> 
<dt><b>property interfaces</b></dt> 
<dd>Interfaces of the DBus specification.</dd>
</dl>

<dl> 
<dt><b>property members</b></dt> 
<dd>Members of the DBus specification.</dd>
</dl>
<dl> 
<dt><b>exception DBusSpecificationError</b></dt> 
<dd>Bases: <b>Exception</b> <p>Exception for the DBus specification errors.</p> </dd>
</dl><dl> 
<dt><b>class DBusSpecificationParser</b></dt> 
<dd>Bases: <b>object</b> <p>Class for parsing DBus XML specification.</p> </dd>
</dl> <dl> 
<dt><b>classmethod parse_specification(xml, factory=&lt;class 'dasbus.specification.DBusSpecification'&gt;)</b></dt> 
<dd>Generate a representation of a DBus XML specification.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>xml</b> -- the XML specification to parse</li> <li><b>factory</b> -- the DBus specification factory</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a representation od the DBus specification</dd>
</dl>

<dl> 
<dt><b>xml_parser</b></dt> 
<dd>alias of <b>XMLParser</b></dd>
</dl>
<h3>dasbus.structure module</h3> <dl> 
<dt><b>class DBusData</b></dt> 
<dd>Bases: <b>object</b> <p>Object representation of data in a DBus structure.</p> <p>Classes derived from this class should represent specific types of DBus structures. They will support a conversion from a DBus structure of this type to a Python object and back.</p> </dd>
</dl> <dl> 
<dt><b>classmethod from_structure(structure: Dict[str, Variant])</b></dt> 
<dd>Convert a DBus structure to a data object.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>structure</b> -- a DBus structure</dd> 
<dt><b>Returns</b></dt> 
<dd>a data object</dd>
</dl>

<dl> 
<dt><b>classmethod from_structure_list(structures: List[Dict[str, Variant]])</b></dt> 
<dd>Convert DBus structures to data objects.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>structures</b> -- a list of DBus structures</dd> 
<dt><b>Returns</b></dt> 
<dd>a list of data objects</dd>
</dl>

<dl> 
<dt><b>classmethod to_structure(data) -&gt; Dict[str, Variant]</b></dt> 
<dd>Convert this data object to a DBus structure.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>a DBus structure</dd>
</dl>

<dl> 
<dt><b>classmethod to_structure_list(objects) -&gt; List[Dict[str, Variant]]</b></dt> 
<dd>Convert data objects to DBus structures.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>objects</b> -- a list of data objects</dd> 
<dt><b>Returns</b></dt> 
<dd>a list of DBus structures</dd>
</dl>
<dl> 
<dt><b>exception DBusStructureError</b></dt> 
<dd>Bases: <b>Exception</b> <p>General exception for DBus structure errors.</p> </dd>
</dl><dl> 
<dt><b>compare_data(obj, other)</b></dt> 
<dd>Compare data of the given data objects.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>obj</b> -- a data object</li> <li><b>other</b> -- another data object</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>True if the data is equal, otherwise False</dd>
</dl>
<dl> 
<dt><b>generate_string_from_data(obj, skip=None, add=None)</b></dt> 
<dd>Generate a string representation of a data object. <p>Set the argument 'skip' to skip attributes with sensitive data.</p> <p>Set the argument 'add' to add other values to the string representation. The attributes in the string representation will be sorted alphabetically.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>obj</b> -- a data object</li> <li><b>skip</b> -- a list of names that should be skipped or None</li> <li><b>add</b> -- a dictionary of attributes to add or None</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>a string representation of the data object</dd>
</dl>
<h3>dasbus.typing module</h3> <dl> 
<dt><b>Bool</b></dt> 
<dd>alias of <b>bool</b></dd>
</dl><dl> 
<dt><b>Double</b></dt> 
<dd>alias of <b>float</b></dd>
</dl><dl> 
<dt><b>Int</b></dt> 
<dd>alias of <b>int</b></dd>
</dl><dl> 
<dt><b>Str</b></dt> 
<dd>alias of <b>str</b></dd>
</dl><dl> 
<dt><b>class Variant(format_string, value)</b></dt> 
<dd>Bases: <b>Variant</b></dd>
</dl> <dl> 
<dt><b>Constructors</b></dt> 

</dl>
 
<pre>new_array(child_type:GLib.VariantType=None, children:list=None) -&gt; GLib.Variant
new_boolean(value:bool) -&gt; GLib.Variant
new_byte(value:int) -&gt; GLib.Variant
new_bytestring(string:list) -&gt; GLib.Variant
new_bytestring_array(strv:list) -&gt; GLib.Variant
new_dict_entry(key:GLib.Variant, value:GLib.Variant) -&gt; GLib.Variant
new_double(value:float) -&gt; GLib.Variant
new_fixed_array(element_type:GLib.VariantType, elements=None, n_elements:int, element_size:int) -&gt; GLib.Variant
new_from_bytes(type:GLib.VariantType, bytes:GLib.Bytes, trusted:bool) -&gt; GLib.Variant
new_from_data(type:GLib.VariantType, data:list, trusted:bool, notify:GLib.DestroyNotify, user_data=None) -&gt; GLib.Variant
new_handle(value:int) -&gt; GLib.Variant
new_int16(value:int) -&gt; GLib.Variant
new_int32(value:int) -&gt; GLib.Variant
new_int64(value:int) -&gt; GLib.Variant
new_maybe(child_type:GLib.VariantType=None, child:GLib.Variant=None) -&gt; GLib.Variant
new_object_path(object_path:str) -&gt; GLib.Variant
new_objv(strv:list) -&gt; GLib.Variant
new_signature(signature:str) -&gt; GLib.Variant
new_string(string:str) -&gt; GLib.Variant
new_strv(strv:list) -&gt; GLib.Variant
new_tuple(children:list) -&gt; GLib.Variant
new_uint16(value:int) -&gt; GLib.Variant
new_uint32(value:int) -&gt; GLib.Variant
new_uint64(value:int) -&gt; GLib.Variant
new_variant(value:GLib.Variant) -&gt; GLib.Variant
</pre>

<dl> 
<dt><b>get_string(self) -&gt; str, length:int</b></dt> 

</dl>

<dl> 
<dt><b>keys()</b></dt> 

</dl>

<dl> 
<dt><b>static new_tuple(children: list) -&gt; GLib.Variant</b></dt> 

</dl>

<dl> 
<dt><b>classmethod split_signature(signature)</b></dt> 
<dd>Return a list of the element signatures of the topmost signature tuple. <p>If the signature is not a tuple, it returns one element with the entire signature. If the signature is an empty tuple, the result is [].</p> <p>This is useful for e. g. iterating over method parameters which are passed as a single Variant.</p> </dd>
</dl>

<dl> 
<dt><b>unpack()</b></dt> 
<dd>Decompose a GVariant into a native Python object.</dd>
</dl>
<dl> 
<dt><b>class VariantType(**kwargs)</b></dt> 
<dd>Bases: <b>Boxed</b></dd>
</dl> <dl> 
<dt><b>Constructors</b></dt> 

</dl>
 
<pre>new(type_string:str) -&gt; GLib.VariantType
new_array(element:GLib.VariantType) -&gt; GLib.VariantType
new_dict_entry(key:GLib.VariantType, value:GLib.VariantType) -&gt; GLib.VariantType
new_maybe(element:GLib.VariantType) -&gt; GLib.VariantType
new_tuple(items:list) -&gt; GLib.VariantType
</pre>

<dl> 
<dt><b>checked_</b></dt> 

</dl>

<dl> 
<dt><b>copy</b></dt> 

</dl>

<dl> 
<dt><b>dup_string</b></dt> 

</dl>

<dl> 
<dt><b>element</b></dt> 

</dl>

<dl> 
<dt><b>equal</b></dt> 

</dl>

<dl> 
<dt><b>first</b></dt> 

</dl>

<dl> 
<dt><b>free</b></dt> 

</dl>

<dl> 
<dt><b>get_string_length</b></dt> 

</dl>

<dl> 
<dt><b>hash</b></dt> 

</dl>

<dl> 
<dt><b>is_array</b></dt> 

</dl>

<dl> 
<dt><b>is_basic</b></dt> 

</dl>

<dl> 
<dt><b>is_container</b></dt> 

</dl>

<dl> 
<dt><b>is_definite</b></dt> 

</dl>

<dl> 
<dt><b>is_dict_entry</b></dt> 

</dl>

<dl> 
<dt><b>is_maybe</b></dt> 

</dl>

<dl> 
<dt><b>is_subtype_of</b></dt> 

</dl>

<dl> 
<dt><b>is_tuple</b></dt> 

</dl>

<dl> 
<dt><b>is_variant</b></dt> 

</dl>

<dl> 
<dt><b>key</b></dt> 

</dl>

<dl> 
<dt><b>n_items</b></dt> 

</dl>

<dl> 
<dt><b>classmethod new(type_string: str) -&gt; GLib.VariantType</b></dt> 

</dl>

<dl> 
<dt><b>classmethod new_array(element: GLib.VariantType) -&gt; GLib.VariantType</b></dt> 

</dl>

<dl> 
<dt><b>classmethod new_dict_entry(key: GLib.VariantType, value: GLib.VariantType) -&gt; GLib.VariantType</b></dt> 

</dl>

<dl> 
<dt><b>classmethod new_maybe(element: GLib.VariantType) -&gt; GLib.VariantType</b></dt> 

</dl>

<dl> 
<dt><b>classmethod new_tuple(items: list) -&gt; GLib.VariantType</b></dt> 

</dl>

<dl> 
<dt><b>next</b></dt> 

</dl>

<dl> 
<dt><b>string_get_depth_</b></dt> 

</dl>

<dl> 
<dt><b>string_is_valid</b></dt> 

</dl>

<dl> 
<dt><b>string_scan</b></dt> 

</dl>

<dl> 
<dt><b>value</b></dt> 

</dl>
<dl> 
<dt><b>class VariantUnpacker</b></dt> 
<dd>Bases: <b>VariantUnpacking</b> <p>Class for unpacking variants.</p> </dd>
</dl> <dl> 
<dt><b>classmethod apply(variant)</b></dt> 
<dd>Unpack the specified variant.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>variant</b> -- a variant to unpack</dd> 
<dt><b>Returns</b></dt> 
<dd>an unpacked value</dd>
</dl>
<dl> 
<dt><b>class VariantUnpacking</b></dt> 
<dd>Bases: <b>object</b> <p>Set of functions of unpacking a variant.</p> <p>This class is doing the same as the unpack method of the Variant class, but it allows to reuse the code for other variant modifications.</p> </dd>
</dl><dl> 
<dt><b>class VariantUnwrapper</b></dt> 
<dd>Bases: <b>VariantUnpacking</b> <p>Class for unwrapping variants.</p> </dd>
</dl> <dl> 
<dt><b>classmethod apply(variant)</b></dt> 
<dd>Unwrap the specified variant.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>variant</b> -- a variant to unwrap</dd> 
<dt><b>Returns</b></dt> 
<dd>a unwrapped value</dd>
</dl>
<dl> 
<dt><b>get_dbus_type(type_hint)</b></dt> 
<dd>Return DBus representation of a type hint.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>type_hint</b> -- a type hint</dd> 
<dt><b>Returns</b></dt> 
<dd>a string with DBus representation</dd>
</dl>
<dl> 
<dt><b>get_native(value)</b></dt> 
<dd>Decompose a DBus value into a native Python object. <p>This function is useful for testing, when the DBus library doesn't decompose arguments and return values of DBus calls.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>value</b> -- a DBus value</dd> 
<dt><b>Returns</b></dt> 
<dd>a native Python object</dd>
</dl>
<dl> 
<dt><b>get_type_arguments(type_hint)</b></dt> 
<dd>Get the arguments of the type hint. <p>For example, Str and Int are arguments of the type hint Tuple(Str, Int).</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>type_hint</b> -- a type hint</dd> 
<dt><b>Returns</b></dt> 
<dd>a type arguments</dd>
</dl>
<dl> 
<dt><b>get_variant(type_hint, value)</b></dt> 
<dd>Return a variant data type. <p>The type of a variant is specified with a type hint.</p> <p>Example:</p> </dd>
</dl> 
<pre>v1 = get_variant(Bool, True)
v2 = get_variant(List[Int], [1,2,3])
</pre>

<dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>type_hint</b> -- a type hint or a type string</li> <li><b>value</b> -- a value of the variant</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>an instance of Variant</dd>
</dl>
<dl> 
<dt><b>get_variant_type(type_hint)</b></dt> 
<dd>Return a type of a variant data type.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>type_hint</b> -- a type hint or a type string</dd> 
<dt><b>Returns</b></dt> 
<dd>an instance of VariantType</dd>
</dl>
<dl> 
<dt><b>is_base_type(type_hint, base_type)</b></dt> 
<dd>Is the given base type a base of the specified type hint? <p>For example, List is a base of the type hint List[Int] and Int is a base of the type hint Int. A class is a base of itself and of every subclass of this class.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>type_hint</b> -- a type hint</li> <li><b>base_type</b> -- a base type</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>True or False</dd>
</dl>
<dl> 
<dt><b>is_tuple_of_one(type_hint)</b></dt> 
<dd>Is the type hint a tuple of one item?</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>type_hint</b> -- a type hint or a type string</dd> 
<dt><b>Returns</b></dt> 
<dd>True or False</dd>
</dl>
<dl> 
<dt><b>unwrap_variant(variant)</b></dt> 
<dd>Unwrap a variant data type. <p>Unlike the unpack method of the Variant class, this function doesn't recursively unpacks all variants in the data structure. It will unpack only the topmost variant.</p> <p>The implementation is inspired by the unpack method.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>variant</b> -- a variant</dd> 
<dt><b>Returns</b></dt> 
<dd>a value</dd>
</dl>
<h3>dasbus.xml module</h3> <dl> 
<dt><b>class XMLGenerator</b></dt> 
<dd>Bases: <b>XMLParser</b> <p>Class for generating XML.</p> </dd>
</dl> <dl> 
<dt><b>static add_child(parent_element, child_element)</b></dt> 
<dd>Append the child element to the parent element.</dd>
</dl>

<dl> 
<dt><b>static add_comment(element, comment)</b></dt> 

</dl>

<dl> 
<dt><b>static create_interface(name)</b></dt> 
<dd>Create an interface element.</dd>
</dl>

<dl> 
<dt><b>static create_method(name)</b></dt> 
<dd>Create a method element.</dd>
</dl>

<dl> 
<dt><b>static create_node()</b></dt> 
<dd>Create a node element called node.</dd>
</dl>

<dl> 
<dt><b>static create_parameter(name, param_type, direction)</b></dt> 
<dd>Create a parameter element.</dd>
</dl>

<dl> 
<dt><b>static create_property(name, property_type, access)</b></dt> 
<dd>Create a property element.</dd>
</dl>

<dl> 
<dt><b>static create_signal(name)</b></dt> 
<dd>Create a signal element.</dd>
</dl>

<dl> 
<dt><b>static element_to_xml(element)</b></dt> 
<dd>Return XML of the element.</dd>
</dl>

<dl> 
<dt><b>static prettify_xml(xml)</b></dt> 
<dd>Return pretty printed normalized XML. <p>Python 3.8 changed the order of the attributes and introduced the function canonicalize that should be used to normalize XML.</p> </dd>
</dl>
<dl> 
<dt><b>class XMLParser</b></dt> 
<dd>Bases: <b>object</b> <p>Class for parsing XML.</p> </dd>
</dl> <dl> 
<dt><b>static get_access(node)</b></dt> 

</dl>

<dl> 
<dt><b>static get_direction(node)</b></dt> 

</dl>

<dl> 
<dt><b>static get_interfaces_from_node(node_element)</b></dt> 
<dd>Return a dictionary of interfaces defined in a node element.</dd>
</dl>

<dl> 
<dt><b>static get_name(node)</b></dt> 

</dl>

<dl> 
<dt><b>static get_type(node)</b></dt> 

</dl>

<dl> 
<dt><b>static has_name(node, node_name)</b></dt> 

</dl>

<dl> 
<dt><b>static is_interface(member_node)</b></dt> 

</dl>

<dl> 
<dt><b>static is_member(member_node)</b></dt> 

</dl>

<dl> 
<dt><b>static is_method(member_node)</b></dt> 

</dl>

<dl> 
<dt><b>static is_parameter(member_node)</b></dt> 

</dl>

<dl> 
<dt><b>static is_property(member_node)</b></dt> 

</dl>

<dl> 
<dt><b>static is_signal(member_node)</b></dt> 

</dl>

<dl> 
<dt><b>static xml_to_element(xml)</b></dt> 

</dl>
<h3>Examples</h3>
<p>Look at the complete examples &lt;https://github.com/rhinstaller/dasbus/tree/master/examples&gt; or DBus services &lt;https://github.com/rhinstaller/anaconda/tree/master/pyanaconda/modules&gt; of the Anaconda Installer for more inspiration.</p> <h3>Basic usage</h3>
<p>Show the current hostname.</p> 
<pre>from dasbus.connection import SystemMessageBus
bus = SystemMessageBus()
proxy = bus.get_proxy(
    &quot;org.freedesktop.hostname1&quot;,
    &quot;/org/freedesktop/hostname1&quot;
)
print(proxy.Hostname)
</pre>
<p>Send a notification to the notification server.</p> 
<pre>from dasbus.connection import SessionMessageBus
bus = SessionMessageBus()
proxy = bus.get_proxy(
    &quot;org.freedesktop.Notifications&quot;,
    &quot;/org/freedesktop/Notifications&quot;
)
id = proxy.Notify(
    &quot;&quot;, 0, &quot;face-smile&quot;, &quot;Hello World!&quot;,
    &quot;This notification can be ignored.&quot;,
    [], {}, 0
)
print(&quot;The notification {} was sent.&quot;.format(id))
</pre>
<p>Handle a closed notification.</p> 
<pre>from dasbus.loop import EventLoop
loop = EventLoop()
from dasbus.connection import SessionMessageBus
bus = SessionMessageBus()
proxy = bus.get_proxy(
    &quot;org.freedesktop.Notifications&quot;,
    &quot;/org/freedesktop/Notifications&quot;
)
def callback(id, reason):
    print(&quot;The notification {} was closed.&quot;.format(id))
proxy.NotificationClosed.connect(callback)
loop.run()
</pre>
<p>Asynchronously fetch a list of network devices.</p> 
<pre>from dasbus.loop import EventLoop
loop = EventLoop()
from dasbus.connection import SystemMessageBus
bus = SystemMessageBus()
proxy = bus.get_proxy(
    &quot;org.freedesktop.NetworkManager&quot;,
    &quot;/org/freedesktop/NetworkManager&quot;
)
def callback(call):
    print(call())
proxy.GetDevices(callback=callback)
loop.run()
</pre>
<p>Define the org.example.HelloWorld service.</p> 
<pre>class HelloWorld(object):
    __dbus_xml__ = &quot;&quot;&quot;
    &lt;node&gt;
        &lt;interface name=&quot;org.example.HelloWorld&quot;&gt;
            &lt;method name=&quot;Hello&quot;&gt;
                &lt;arg direction=&quot;in&quot; name=&quot;name&quot; type=&quot;s&quot; /&gt;
                &lt;arg direction=&quot;out&quot; name=&quot;return&quot; type=&quot;s&quot; /&gt;
            &lt;/method&gt;
        &lt;/interface&gt;
    &lt;/node&gt;
    &quot;&quot;&quot;
    def Hello(self, name):
        return &quot;Hello {}!&quot;.format(name)
</pre>
<p>Define the org.example.HelloWorld service with an automatically generated XML specification.</p> 
<pre>from dasbus.server.interface import dbus_interface
from dasbus.typing import Str
@dbus_interface(&quot;org.example.HelloWorld&quot;)
class HelloWorld(object):
    def Hello(self, name: Str) -&gt; Str:
        return &quot;Hello {}!&quot;.format(name)
print(HelloWorld.__dbus_xml__)
</pre>
<p>Publish the org.example.HelloWorld service on the session message bus.</p> 
<pre>from dasbus.connection import SessionMessageBus
bus = SessionMessageBus()
bus.publish_object(&quot;/org/example/HelloWorld&quot;, HelloWorld())
bus.register_service(&quot;org.example.HelloWorld&quot;)
from dasbus.loop import EventLoop
loop = EventLoop()
loop.run()
</pre>
<h3>Support for Unix file descriptors</h3>
<p>The support for Unix file descriptors is disabled by default. It needs to be explicitly enabled when you create a DBus proxy or publish a DBus object that could send or receive Unix file descriptors.</p>
<p><b>Warning:</b></p> <p>This functionality is supported only on UNIX.</p><p>Send and receive Unix file descriptors with a DBus proxy.</p> 
<pre>import os
from dasbus.connection import SystemMessageBus
from dasbus.unix import GLibClientUnix
bus = SystemMessageBus()
proxy = bus.get_proxy(
    &quot;org.freedesktop.login1&quot;,
    &quot;/org/freedesktop/login1&quot;,
    client=GLibClientUnix
)
fd = proxy.Inhibit(
    &quot;sleep&quot;, &quot;my-example&quot;, &quot;Running an example&quot;, &quot;block&quot;
)
proxy.ListInhibitors()
os.close(fd)
</pre>
<p>Allow to send and receive Unix file descriptors within the /org/example/HelloWorld DBus object.</p> 
<pre>from dasbus.unix import GLibServerUnix
bus.publish_object(
    &quot;/org/example/HelloWorld&quot;,
    HelloWorld(),
    server=GLibServerUnix
)
</pre>
<h3>Management of DBus names and paths</h3>
<p>Use constants to define DBus services and objects.</p> 
<pre>from dasbus.connection import SystemMessageBus
from dasbus.identifier import DBusServiceIdentifier, DBusObjectIdentifier
NETWORK_MANAGER_NAMESPACE = (
    &quot;org&quot;, &quot;freedesktop&quot;, &quot;NetworkManager&quot;
)
NETWORK_MANAGER = DBusServiceIdentifier(
    namespace=NETWORK_MANAGER_NAMESPACE,
    message_bus=SystemMessageBus()
)
NETWORK_MANAGER_SETTINGS = DBusObjectIdentifier(
    namespace=NETWORK_MANAGER_NAMESPACE,
    basename=&quot;Settings&quot;
)
</pre>
<p>Create a proxy of the org.freedesktop.NetworkManager service.</p> 
<pre>proxy = NETWORK_MANAGER.get_proxy()
print(proxy.NetworkingEnabled)
</pre>
<p>Create a proxy of the /org/freedesktop/NetworkManager/Settings object.</p> 
<pre>proxy = NETWORK_MANAGER.get_proxy(NETWORK_MANAGER_SETTINGS)
print(proxy.Hostname)
</pre>
<p>See a complete example &lt;https://github.com/rhinstaller/dasbus/tree/master/examples/05_chat&gt;.</p> <h3>Error handling</h3>
<p>Use exceptions to propagate and handle DBus errors. Create an error mapper and a decorator for mapping Python exception classes to DBus error names.</p> 
<pre>from dasbus.error import ErrorMapper, DBusError, get_error_decorator
error_mapper = ErrorMapper()
dbus_error = get_error_decorator(error_mapper)
</pre>
<p>Use the decorator to register Python exceptions that represent DBus errors. These exceptions can be raised by DBus services and caught by DBus clients in the try-except block.</p> 
<pre>@dbus_error(&quot;org.freedesktop.DBus.Error.InvalidArgs&quot;)
class InvalidArgs(DBusError):
    pass
</pre>
<p>The message bus will use the specified error mapper to automatically transform Python exceptions to DBus errors and back.</p> 
<pre>from dasbus.connection import SessionMessageBus
bus = SessionMessageBus(error_mapper=error_mapper)
</pre>
<p>See a complete example &lt;https://github.com/rhinstaller/dasbus/tree/master/examples/04_register&gt;.</p> <h3>Timeout for a DBus call</h3>
<p>Call DBus methods with a timeout (specified in milliseconds).</p> 
<pre>proxy = NETWORK_MANAGER.get_proxy()
try:
    proxy.CheckConnectivity(timeout=3)
except TimeoutError:
    print(&quot;The call timed out!&quot;)
</pre>
<h3>Support for DBus structures</h3>
<p>Represent DBus structures by Python objects. A DBus structure is a dictionary of attributes that maps attribute names to variants with attribute values. Use Python objects to define such structures. They can be easily converted to a dictionary, send via DBus and converted back to an object.</p> 
<pre>from dasbus.structure import DBusData
from dasbus.typing import Str, get_variant
class UserData(DBusData):
    def __init__(self):
        self._name = &quot;&quot;
    @property
    def name(self) -&gt; Str:
        return self._name
    @name.setter
    def name(self, name):
        self._name = name
data = UserData()
data.name = &quot;Alice&quot;
print(UserData.to_structure(data))
print(UserData.from_structure({
    &quot;name&quot;: get_variant(Str, &quot;Bob&quot;)
}))
</pre>
<p>See a complete example &lt;https://github.com/rhinstaller/dasbus/tree/master/examples/04_register&gt;.</p> <h3>Management of dynamic DBus objects</h3>
<p>Create Python objects that can be automatically published on DBus. These objects are usually managed by DBus containers and published on demand.</p> 
<pre>from dasbus.server.interface import dbus_interface
from dasbus.server.template import InterfaceTemplate
from dasbus.server.publishable import Publishable
from dasbus.typing import Str
@dbus_interface(&quot;org.example.Chat&quot;)
class ChatInterface(InterfaceTemplate):
    def Send(self, message: Str):
        return self.implementation.send()
class Chat(Publishable):
    def for_publication(self):
        return ChatInterface(self)
    def send(self, message):
        print(message)
</pre>
<p>Use DBus containers to automatically publish dynamically created Python objects. A DBus container converts publishable Python objects into DBus paths and back. It generates unique DBus paths in the specified namespace and assigns them to objects. Each object is published when its DBus path is requested for the first time.</p> 
<pre>from dasbus.connection import SessionMessageBus
from dasbus.server.container import DBusContainer
container = DBusContainer(
    namespace=(&quot;org&quot;, &quot;example&quot;, &quot;Chat&quot;),
    message_bus=SessionMessageBus()
)
print(container.to_object_path(Chat()))
</pre>
<p>See a complete example &lt;https://github.com/rhinstaller/dasbus/tree/master/examples/05_chat&gt;.</p> <h2>INDICES AND TABLES</h2> <ul> <li>Index</li> <li>Module Index</li> <li>Search Page</li>
</ul><h2>Author</h2>
<p>Vendula Poncova</p> <h2>Copyright</h2>
<p>2020, Vendula Poncova</p>
