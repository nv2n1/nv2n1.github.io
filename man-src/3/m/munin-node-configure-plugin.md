---
title: "Munin::Node::Configure::Plugin(3)"
name: "munin-node-configure-plugin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-configure-plugin/"
description: "Munin::Node::Configure::Plugin – Class representing a plugin, along with its installed and suggested services."
---

<p>Munin::Node::Configure::Plugin – Class representing a plugin, along with its installed and suggested services.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $plugin = Munin::Node::Configure::Plugin-&gt;new();</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new(%args)</b></dt> 
<dd>Constructor. <p>Required arguments are 'name' and 'path', which should be the basename and full path of the plugin, respectively.</p> </dd> 
<dt><b>is_wildcard()</b></dt> 
<dd>Returns true if the plugin is a wildcard. In the case of SNMP plugins, only double-wild plugins will return true (ie. 'snmp__memory' would return false, but 'snmp__if_' would return true).</dd> 
<dt><b>is_snmp()</b></dt> 
<dd>Returns true if the plugin is an SNMP plugin.</dd> 
<dt><b>in_family(@families)</b></dt> 
<dd>Returns true if plugin's family is in @families, false otherwise.</dd> 
<dt><b>is_installed()</b></dt> 
<dd>Returns 'yes' if one or more links to this plugin exist in the service directory, 'no' otherwise.</dd> 
<dt><b>suggestion_string()</b></dt> 
<dd>Returns a string detailing whether or not autoconf considers that the plugin should be installed. The string may also report the reason why the plugin declined to be installed, or the list of suggestions it provided, if this information is available.</dd> 
<dt><b>installed_services_string()</b></dt> 
<dd>Returns a string detailing which wildcards are installed for this plugin.</dd> 
<dt><b>services_to_add()</b></dt> 
 
<dt><b>services_to_remove()</b></dt> 
<dd>Return a list of service names that should be added or removed for this plugin.</dd> 
<dt><b>add_instance($name)</b></dt> 
<dd>Associates a link from the service directory with this plugin.</dd> 
<dt><b>add_suggestions(@suggestions)</b></dt> 
<dd>Adds @suggestions to the list of suggested wildcards for this plugin. They are not validated.</dd> 
<dt><b>read_magic_markers()</b></dt> 
<dd>Sets the family and capabilities from the magic markers embedded in the plugin's executable, as specified by &lt;http://munin-monitoring.org/wiki/ConcisePlugins#Magicmarkers&gt;</dd> 
<dt><b>parse_autoconf_response(@response)</b></dt> 
<dd>Parses and validates the autoconf response from the plugin, in the format specified by &lt;http://munin-monitoring.org/wiki/ConcisePlugins#autoconf&gt; <p>Invalid input will cause an error to be logged against the plugin.</p> </dd> 
<dt><b>parse_suggest_response(@response)</b></dt> 
<dd>Validates the suggestions from the plugin. <p>Invalid suggestions will cause an error to be logged against the plugin.</p> </dd> 
<dt><b>parse_snmpconf_response(@response)</b></dt> 
<dd>Parses and validates the snmpconf response from the plugin, in the format specified by &lt;http://munin-monitoring.org/wiki/ConcisePlugins#suggest&gt; <p>Invalid or inconsistent input will cause an error to be logged against the plugin.</p> </dd> 
<dt><b>log_error($message)</b></dt> 
<dd>Logs an error for later retrieval. The error will also be displayed if debugging output is enabled.</dd>
</dl>
