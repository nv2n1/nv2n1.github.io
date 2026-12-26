---
title: "collectd-java(5)"
name: "collectd-java"
section: "5"
letter: "c"
url: "/docs/linux/man/5-collectd-java/"
description: "collectd-java – Documentation of collectd's \"java plugin\""
---

<p>collectd-java – Documentation of collectd's &quot;java plugin&quot;</p> <h2>SYNOPSIS</h2>
<pre><code> LoadPlugin "java"
 &lt;Plugin "java"&gt;
   JVMArg "-verbose:jni"
   JVMArg "-Djava.class.path=/opt/collectd/lib/collectd/bindings/java"
   
   LoadPlugin "org.collectd.java.Foobar"
   &lt;Plugin "org.collectd.java.Foobar"&gt;
     # To be parsed by the plugin
   &lt;/Plugin&gt;
 &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Java</i> plugin embeds a <i>Java Virtual Machine</i> (JVM) into <i>collectd</i> and provides a Java interface to part of collectd's API. This makes it possible to write additions to the daemon in Java.</p>
<p>This plugin is similar in nature to, but shares no code with, the <i>Perl</i> plugin by Sebastian Harl, see <b><a href="/docs/linux/man/5-collectd-perl/">collectd-perl</a></b>(5) for details.</p> <h2>CONFIGURATION</h2>
<p>A short outline of this plugin's configuration can be seen in &quot;SYNOPSIS&quot; above. For a complete list of all configuration options and their semantics please read &quot;Plugin java&quot; in <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5).</p> <h2>OVERVIEW</h2>
<p>When writing additions for collectd in Java, the underlying C base is mostly hidden from you. All complex data types are converted to their Java counterparts before they're passed to your functions. These Java classes reside in the <i>org.collectd.api</i> namespace.</p>
<p>The <i>Java</i> plugin will create one object of each class configured with the <b>LoadPlugin</b> option. The constructor of this class can then register &quot;callback methods&quot;, i. e. methods that will be called by the daemon when appropriate.</p>
<p>The available classes are:</p>
<dl> 
<dt><b>org.collectd.api.Collectd</b></dt> 
<dd>All API functions exported to Java are implemented as static functions of this class. See &quot;EXPORTED API FUNCTIONS&quot; below.</dd> 
<dt><b>org.collectd.api.OConfigValue</b></dt> 
<dd>Corresponds to &quot;oconfig_value_t&quot;, defined in <i>src/liboconfig/oconfig.h</i>.</dd> 
<dt><b>org.collectd.api.OConfigItem</b></dt> 
<dd>Corresponds to &quot;oconfig_item_t&quot;, defined in <i>src/liboconfig/oconfig.h</i>.</dd> 
<dt><b>org.collectd.api.DataSource</b></dt> 
<dd>Corresponds to &quot;data_source_t&quot;, defined in <i>src/plugin.h</i>.</dd> 
<dt><b>org.collectd.api.DataSet</b></dt> 
<dd>Corresponds to &quot;data_set_t&quot;, defined in <i>src/plugin.h</i>.</dd> 
<dt><b>org.collectd.api.ValueList</b></dt> 
<dd>Corresponds to &quot;value_list_t&quot;, defined in <i>src/plugin.h</i>.</dd> 
<dt><b>org.collectd.api.Notification</b></dt> 
<dd>Corresponds to &quot;notification_t&quot;, defined in <i>src/plugin.h</i>.</dd>
</dl>
<p>In the remainder of this document, we'll use the short form of these names, for example <b>ValueList</b>. In order to be able to use these abbreviated names, you need to <b>import</b> the classes.</p> <h2>EXPORTED API FUNCTIONS</h2>
<p>All collectd API functions that are available to Java plugins are implemented as <i>public static</i> functions of the <b>Collectd</b> class. This makes calling these functions pretty straight forward. For example, to send an error message to the daemon, you'd do something like this:</p>

<pre>  Collectd.logError (&quot;That wasn't chicken!&quot;);
</pre>
<p>The following are the currently exported functions.</p> <h3>registerConfig</h3>
<p>Signature: <i>int</i> <b>registerConfig</b> (<i>String</i> name, <i>CollectdConfigInterface</i> object);</p>
<p>Registers the <b>config</b> function of <i>object</i> with the daemon.</p>
<p>Returns zero upon success and non-zero when an error occurred.</p>
<p>See &quot;config callback&quot; below.</p> <h3>registerInit</h3>
<p>Signature: <i>int</i> <b>registerInit</b> (<i>String</i> name, <i>CollectdInitInterface</i> object);</p>
<p>Registers the <b>init</b> function of <i>object</i> with the daemon.</p>
<p>Returns zero upon success and non-zero when an error occurred.</p>
<p>See &quot;init callback&quot; below.</p> <h3>registerRead</h3>
<p>Signature: <i>int</i> <b>registerRead</b> (<i>String</i> name, <i>CollectdReadInterface</i> object)</p>
<p>Registers the <b>read</b> function of <i>object</i> with the daemon.</p>
<p>Returns zero upon success and non-zero when an error occurred.</p>
<p>See &quot;read callback&quot; below.</p> <h3>registerWrite</h3>
<p>Signature: <i>int</i> <b>registerWrite</b> (<i>String</i> name, <i>CollectdWriteInterface</i> object)</p>
<p>Registers the <b>write</b> function of <i>object</i> with the daemon.</p>
<p>Returns zero upon success and non-zero when an error occurred.</p>
<p>See &quot;write callback&quot; below.</p> <h3>registerFlush</h3>
<p>Signature: <i>int</i> <b>registerFlush</b> (<i>String</i> name, <i>CollectdFlushInterface</i> object)</p>
<p>Registers the <b>flush</b> function of <i>object</i> with the daemon.</p>
<p>Returns zero upon success and non-zero when an error occurred.</p>
<p>See &quot;flush callback&quot; below.</p> <h3>registerShutdown</h3>
<p>Signature: <i>int</i> <b>registerShutdown</b> (<i>String</i> name, <i>CollectdShutdownInterface</i> object);</p>
<p>Registers the <b>shutdown</b> function of <i>object</i> with the daemon.</p>
<p>Returns zero upon success and non-zero when an error occurred.</p>
<p>See &quot;shutdown callback&quot; below.</p> <h3>registerLog</h3>
<p>Signature: <i>int</i> <b>registerLog</b> (<i>String</i> name, <i>CollectdLogInterface</i> object);</p>
<p>Registers the <b>log</b> function of <i>object</i> with the daemon.</p>
<p>Returns zero upon success and non-zero when an error occurred.</p>
<p>See &quot;log callback&quot; below.</p> <h3>registerNotification</h3>
<p>Signature: <i>int</i> <b>registerNotification</b> (<i>String</i> name, <i>CollectdNotificationInterface</i> object);</p>
<p>Registers the <b>notification</b> function of <i>object</i> with the daemon.</p>
<p>Returns zero upon success and non-zero when an error occurred.</p>
<p>See &quot;notification callback&quot; below.</p> <h3>registerMatch</h3>
<p>Signature: <i>int</i> <b>registerMatch</b> (<i>String</i> name, <i>CollectdMatchFactoryInterface</i> object);</p>
<p>Registers the <b>createMatch</b> function of <i>object</i> with the daemon.</p>
<p>Returns zero upon success and non-zero when an error occurred.</p>
<p>See &quot;match callback&quot; below.</p> <h3>registerTarget</h3>
<p>Signature: <i>int</i> <b>registerTarget</b> (<i>String</i> name, <i>CollectdTargetFactoryInterface</i> object);</p>
<p>Registers the <b>createTarget</b> function of <i>object</i> with the daemon.</p>
<p>Returns zero upon success and non-zero when an error occurred.</p>
<p>See &quot;target callback&quot; below.</p> <h3>dispatchValues</h3>
<p>Signature: <i>int</i> <b>dispatchValues</b> (<i>ValueList</i>)</p>
<p>Passes the values represented by the <b>ValueList</b> object to the &quot;plugin_dispatch_values&quot; function of the daemon. The &quot;data set&quot; (or list of &quot;data sources&quot;) associated with the object are ignored, because &quot;plugin_dispatch_values&quot; will automatically lookup the required data set. It is therefore absolutely okay to leave this blank.</p>
<p>Returns zero upon success or non-zero upon failure.</p> <h3>getDS</h3>
<p>Signature: <i>DataSet</i> <b>getDS</b> (<i>String</i>)</p>
<p>Returns the appropriate <i>type</i> or <b>null</b> if the type is not defined.</p> <h3>logError</h3>
<p>Signature: <i>void</i> <b>logError</b> (<i>String</i>)</p>
<p>Sends a log message with severity <b>ERROR</b> to the daemon.</p> <h3>logWarning</h3>
<p>Signature: <i>void</i> <b>logWarning</b> (<i>String</i>)</p>
<p>Sends a log message with severity <b>WARNING</b> to the daemon.</p> <h3>logNotice</h3>
<p>Signature: <i>void</i> <b>logNotice</b> (<i>String</i>)</p>
<p>Sends a log message with severity <b>NOTICE</b> to the daemon.</p> <h3>logInfo</h3>
<p>Signature: <i>void</i> <b>logInfo</b> (<i>String</i>)</p>
<p>Sends a log message with severity <b>INFO</b> to the daemon.</p> <h3>logDebug</h3>
<p>Signature: <i>void</i> <b>logDebug</b> (<i>String</i>)</p>
<p>Sends a log message with severity <b>DEBUG</b> to the daemon.</p> <h2>REGISTERING CALLBACKS</h2>
<p>When starting up, collectd creates an object of each configured class. The constructor of this class should then register &quot;callbacks&quot; with the daemon, using the appropriate static functions in <b>Collectd</b>, see &quot;EXPORTED API FUNCTIONS&quot; above. To register a callback, the object being passed to one of the register functions must implement an appropriate interface, which are all in the <b>org.collectd.api</b> namespace.</p>
<p>A constructor may register any number of these callbacks, even none. An object without callback methods is never actively called by collectd, but may still call the exported API functions. One could, for example, start a new thread in the constructor and dispatch (submit to the daemon) values asynchronously, whenever one is available.</p>
<p>Each callback method is now explained in more detail:</p> <h3>config callback</h3>
<p>Interface: <b>org.collectd.api.CollectdConfigInterface</b></p>
<p>Signature: <i>int</i> <b>config</b> (<i>OConfigItem</i> ci)</p>
<p>This method is passed a <b>OConfigItem</b> object, if both, method and configuration, are available. <b>OConfigItem</b> is the root of a tree representing the configuration for this plugin. The root itself is the representation of the <b>&lt;Plugin /&gt;</b> block, so in next to all cases the children of the root are the first interesting objects.</p>
<p>To signal success, this method has to return zero. Anything else will be considered an error condition and the plugin will be disabled entirely.</p>
<p>See &quot;registerConfig&quot; above.</p> <h3>init callback</h3>
<p>Interface: <b>org.collectd.api.CollectdInitInterface</b></p>
<p>Signature: <i>int</i> <b>init</b> ()</p>
<p>This method is called after the configuration has been handled. It is supposed to set up the plugin. e. g. start threads, open connections, or check if can do anything useful at all.</p>
<p>To signal success, this method has to return zero. Anything else will be considered an error condition and the plugin will be disabled entirely.</p>
<p>See &quot;registerInit&quot; above.</p> <h3>read callback</h3>
<p>Interface: <b>org.collectd.api.CollectdReadInterface</b></p>
<p>Signature: <i>int</i> <b>read</b> ()</p>
<p>This method is called periodically and is supposed to gather statistics in whatever fashion. These statistics are represented as a <b>ValueList</b> object and sent to the daemon using dispatchValues.</p>
<p>To signal success, this method has to return zero. Anything else will be considered an error condition and cause an appropriate message to be logged. Currently, returning non-zero does not have any other effects. In particular, Java &quot;read&quot;-methods are not suspended for increasing intervals like C &quot;read&quot;-functions.</p>
<p>See &quot;registerRead&quot; above.</p> <h3>write callback</h3>
<p>Interface: <b>org.collectd.api.CollectdWriteInterface</b></p>
<p>Signature: <i>int</i> <b>write</b> (<i>ValueList</i> vl)</p>
<p>This method is called whenever a value is dispatched to the daemon. The corresponding C &quot;write&quot;-functions are passed a &quot;data_set_t&quot;, so they can decide which values are absolute values (gauge) and which are counter values. To get the corresponding &quot;List&lt;DataSource&gt;&quot;, call the <b>getDataSource</b> method of the <b>ValueList</b> object.</p>
<p>To signal success, this method has to return zero. Anything else will be considered an error condition and cause an appropriate message to be logged.</p>
<p>See &quot;registerWrite&quot; above.</p> <h3>flush callback</h3>
<p>Interface: <b>org.collectd.api.CollectdFlushInterface</b></p>
<p>Signature: <i>int</i> <b>flush</b> (<i>int</i> timeout, <i>String</i> identifier)</p>
<p>This method is called when the daemon received a flush command. This can either be done using the &quot;USR1&quot; signal (see <b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1)) or using the <i>unixsock</i> plugin (see <b><a href="/docs/linux/man/5-collectd-unixsock/">collectd-unixsock</a></b>(5)).</p>
<p>If <i>timeout</i> is greater than zero, only values older than this number of seconds should be flushed. To signal that all values should be flushed regardless of age, this argument is set to a negative number.</p>
<p>The <i>identifier</i> specifies which value should be flushed. If it is not possible to flush one specific value, flush all values. To signal that all values should be flushed, this argument is set to <i>null</i>.</p>
<p>To signal success, this method has to return zero. Anything else will be considered an error condition and cause an appropriate message to be logged.</p>
<p>See &quot;registerFlush&quot; above.</p> <h3>shutdown callback</h3>
<p>Interface: <b>org.collectd.api.CollectdShutdownInterface</b></p>
<p>Signature: <i>int</i> <b>shutdown</b> ()</p>
<p>This method is called when the daemon is shutting down. You should not rely on the destructor to clean up behind the object but use this function instead.</p>
<p>To signal success, this method has to return zero. Anything else will be considered an error condition and cause an appropriate message to be logged.</p>
<p>See &quot;registerShutdown&quot; above.</p> <h3>log callback</h3>
<p>Interface: <b>org.collectd.api.CollectdLogInterface</b></p>
<p>Signature: <i>void</i> <b>log</b> (<i>int</i> severity, <i>String</i> message)</p>
<p>This callback can be used to receive log messages from the daemon.</p>
<p>The argument <i>severity</i> is one of:</p>
<ul> <li>org.collectd.api.Collectd.LOG_ERR</li> <li>org.collectd.api.Collectd.LOG_WARNING</li> <li>org.collectd.api.Collectd.LOG_NOTICE</li> <li>org.collectd.api.Collectd.LOG_INFO</li> <li>org.collectd.api.Collectd.LOG_DEBUG</li>
</ul>
<p>The function does not return any value.</p>
<p>See &quot;registerLog&quot; above.</p> <h3>notification callback</h3>
<p>Interface: <b>org.collectd.api.CollectdNotificationInterface</b></p>
<p>Signature: <i>int</i> <b>notification</b> (<i>Notification</i> n)</p>
<p>This callback can be used to receive notifications from the daemon.</p>
<p>To signal success, this method has to return zero. Anything else will be considered an error condition and cause an appropriate message to be logged.</p>
<p>See &quot;registerNotification&quot; above.</p> <h3>match callback</h3>
<p>The match (and target, see &quot;target callback&quot; below) callbacks work a bit different from the other callbacks above: You don't register a match callback with the daemon directly, but you register a function which, when called, creates an appropriate object. The object creating the &quot;match&quot; objects is called &quot;match factory&quot;.</p>
<p>See &quot;registerMatch&quot; above.</p>
<p><i>Factory object</i></p>
<p>Interface: <b>org.collectd.api.CollectdMatchFactoryInterface</b></p>
<p>Signature: <i>CollectdMatchInterface</i> <b>createMatch</b> (<i>OConfigItem</i> ci);</p>
<p>Called by the daemon to create &quot;match&quot; objects.</p>
<p>Returns: A new object which implements the <b>CollectdMatchInterface</b> interface.</p>
<p><i>Match object</i></p>
<p>Interface: <b>org.collectd.api.CollectdMatchInterface</b></p>
<p>Signature: <i>int</i> <b>match</b> (<i>DataSet</i> ds, <i>ValueList</i> vl);</p>
<p>Called when processing a chain to determine whether or not a <i>ValueList</i> matches. How values are matches is up to the implementing class.</p>
<p>Has to return one of:</p>
<ul> <li><b>Collectd.FC_MATCH_NO_MATCH</b></li> <li><b>Collectd.FC_MATCH_MATCHES</b></li>
</ul> <h3>target callback</h3>
<p>The target (and match, see &quot;match callback&quot; above) callbacks work a bit different from the other callbacks above: You don't register a target callback with the daemon directly, but you register a function which, when called, creates an appropriate object. The object creating the &quot;target&quot; objects is called &quot;target factory&quot;.</p>
<p>See &quot;registerTarget&quot; above.</p>
<p><i>Factory object</i></p>
<p>Interface: <b>org.collectd.api.CollectdTargetFactoryInterface</b></p>
<p>Signature: <i>CollectdTargetInterface</i> <b>createTarget</b> (<i>OConfigItem</i> ci);</p>
<p>Called by the daemon to create &quot;target&quot; objects.</p>
<p>Returns: A new object which implements the <b>CollectdTargetInterface</b> interface.</p>
<p><i>Target object</i></p>
<p>Interface: <b>org.collectd.api.CollectdTargetInterface</b></p>
<p>Signature: <i>int</i> <b>invoke</b> (<i>DataSet</i> ds, <i>ValueList</i> vl);</p>
<p>Called when processing a chain to perform some action. The action performed is up to the implementing class.</p>
<p>Has to return one of:</p>
<ul> <li><b>Collectd.FC_TARGET_CONTINUE</b></li> <li><b>Collectd.FC_TARGET_STOP</b></li> <li><b>Collectd.FC_TARGET_RETURN</b></li>
</ul> <h2>EXAMPLE</h2>
<p>This short example demonstrates how to register a read callback with the daemon:</p>

<pre>  import org.collectd.api.Collectd;
  import org.collectd.api.ValueList;
  
  import org.collectd.api.CollectdReadInterface;
  
  public class Foobar implements CollectdReadInterface
  {
    public Foobar ()
    {
      Collectd.registerRead (&quot;Foobar&quot;, this);
    }
    
    public int read ()
    {
      ValueList vl;
      
      /* Do something... */
      
      Collectd.dispatchValues (vl);
    }
  }
</pre> <h2>PLUGINS</h2>
<p>The following plugins are implemented in <i>Java</i>. Both, the <b>LoadPlugin</b> option and the <b>Plugin</b> block must be inside the <b>&lt;Plugin java&gt;</b> block (see above).</p> <h3>GenericJMX plugin</h3>
<p>The GenericJMX plugin reads <i>Managed Beans</i> (MBeans) from an <i>MBeanServer</i> using JMX. JMX is a generic framework to provide and query various management information. The interface is used by Java processes to provide internal statistics as well as by the <i>Java Virtual Machine</i> (JVM) to provide information about the memory used, threads and so on.</p>
<p>The configuration of the <i>GenericJMX plugin</i> consists of two blocks: <i>MBean</i> blocks that define a mapping of MBean attributes to the “types” used by <i>collectd</i>, and <i>Connection</i> blocks which define the parameters needed to connect to an <i>MBeanServer</i> and what data to collect. The configuration of the <i>SNMP plugin</i> is similar in nature, in case you know it.</p>
<p><i>MBean blocks</i></p>
<p><i>MBean</i> blocks specify what data is retrieved from <i>MBeans</i> and how that data is mapped on the <i>collectd</i> data types. The block requires one string argument, a name. This name is used in the <i>Connection</i> blocks (see below) to refer to a specific <i>MBean</i> block. Therefore, the names must be unique.</p>
<p>The following options are recognized within <i>MBean</i> blocks:</p>
<dl> 
<dt><b>ObjectName</b> <i>pattern</i></dt> 
<dd>Sets the pattern which is used to retrieve <i>MBeans</i> from the <i>MBeanServer</i>. If more than one MBean is returned you should use the <b>InstanceFrom</b> option (see below) to make the identifiers unique. <p>See also: &lt;http://java.sun.com/javase/6/docs/api/javax/management/ObjectName.html&gt;</p> </dd> 
<dt><b>InstancePrefix</b> <i>prefix</i></dt> 
<dd>Prefixes the generated <i>plugin instance</i> with <i>prefix</i>. <i>(optional)</i></dd> 
<dt><b>InstanceFrom</b> <i>property</i></dt> 
<dd>The <i>object names</i> used by JMX to identify <i>MBeans</i> include so called <i>“properties”</i> which are basically key-value-pairs. If the given object name is not unique and multiple MBeans are returned, the values of those properties usually differ. You can use this option to build the <i>plugin instance</i> from the appropriate property values. This option is optional and may be repeated to generate the <i>plugin instance</i> from multiple property values.</dd> 
<dt><b>&lt;value /&gt;</b> blocks</dt> 
<dd>The <i>value</i> blocks map one or more attributes of an <i>MBean</i> to a value list in <i>collectd</i>. There must be at least one Value block within each <i>MBean</i> block.</dd>
</dl> <dl> 
<dt><b>Type</b> type</dt> 
<dd>Sets the data set used within <i>collectd</i> to handle the values of the <i>MBean</i> attribute.</dd> 
<dt><b>InstancePrefix</b> <i>prefix</i></dt> 
<dd>Works like the option of the same name directly beneath the <i>MBean</i> block, but sets the type instance instead. <i>(optional)</i></dd> 
<dt><b>InstanceFrom</b> <i>prefix</i></dt> 
<dd>Works like the option of the same name directly beneath the <i>MBean</i> block, but sets the type instance instead. <i>(optional)</i></dd> 
<dt><b>PluginName</b> <i>name</i></dt> 
<dd>When set, overrides the default setting for the <i>plugin</i> field (&quot;GenericJMX&quot;).</dd> 
<dt><b>Table</b> <b>true</b>|<b>false</b></dt> 
<dd>Set this to true if the returned attribute is a <i>composite type</i>. If set to true, the keys within the <i>composite type</i> is appended to the <i>type instance</i>.</dd> 
<dt><b>Attribute</b> <i>path</i></dt> 
<dd>Sets the name of the attribute from which to read the value. You can access the keys of composite types by using a dot to concatenate the key name to the attribute name. For example: “attrib0.key42”. If <b>Table</b> is set to <b>true</b> <i>path</i> must point to a <i>composite type</i>, otherwise it must point to a numeric type.</dd>
</dl> 
<p><i>Connection blocks</i></p>
<p>Connection blocks specify <i>how</i> to connect to an <i>MBeanServer</i> and what data to retrieve. The following configuration options are available:</p>
<dl> 
<dt><b>Host</b> <i>name</i></dt> 
<dd>Host name used when dispatching the values to <i>collectd</i>. The option sets this field only, it is <i>not</i> used to connect to anything and doesn't need to be a real, resolvable name.</dd> 
<dt><b>ServiceURL</b> <i>URL</i></dt> 
<dd>Specifies how the <i>MBeanServer</i> can be reached. Any string accepted by the <i>JMXServiceURL</i> is valid. <p>See also: &lt;http://java.sun.com/javase/6/docs/api/javax/management/remote/JMXServiceURL.html&gt;</p> </dd> 
<dt><b>User</b> <i>name</i></dt> 
<dd>Use <i>name</i> to authenticate to the server. If not configured, “monitorRole” will be used.</dd> 
<dt><b>Password</b> <i>password</i></dt> 
<dd>Use <i>password</i> to authenticate to the server. If not given, unauthenticated access is used.</dd> 
<dt><b>InstancePrefix</b> <i>prefix</i></dt> 
<dd>Prefixes the generated <i>plugin instance</i> with <i>prefix</i>. If a second <i>InstancePrefix</i> is specified in a referenced <i>MBean</i> block, the prefix specified in the <i>Connection</i> block will appear at the beginning of the <i>plugin instance</i>, the prefix specified in the <i>MBean</i> block will be appended to it.</dd> 
<dt><b>Collect</b> <i>mbean_block_name</i></dt> 
<dd>Configures which of the <i>MBean</i> blocks to use with this connection. May be repeated to collect multiple <i>MBeans</i> from this server.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), <b><a href="/docs/linux/man/5-collectd-perl/">collectd-perl</a></b>(5), <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Florian Forster &lt;octo at collectd.org&gt;</p>
