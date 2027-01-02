---
title: "ifupdown-ng.conf(5)"
name: "ifupdown-ng-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-ifupdown-ng-conf/"
description: "ifupdown-ng.conf – Global configuration file for ifupdown-ng"
---

<p><b>ifupdown-ng.conf</b> - Global configuration file for ifupdown-ng</p> <h2>DESCRIPTION</h2>
<p>ifupdown-ng allows to configure some parts of it's behaviour via global configuration options.</p> <h2>GENERAL CONFIGURATION OPTIONS</h2>
<p><b>allow_addon_scripts</b> <i>bool</i></p>
<p>Enable support for /etc/if-X.d addon scripts. These are used for compatibility with legacy setups, and may be disabled for performance improvements in setups where only ifupdown-ng executors are used. Valid values are <i>0</i> and <i>1</i>, the default is <i>1</i>.</p>
<p><b>auto_executor_selection</b> <i>bool</i></p>
<p>Automatically determine which executors to use. At present, this is done by inserting `use` statements for the namespace a config option has. The namespace is separated from the config option with a dash (`-`). Valid values are <i>0</i> and <i>1</i>, the default is <i>1</i>.</p>
<p><b>use_hostname_for_dhcp</b> <i>bool</i></p>
<p>Automatically learn the hostname property, used for DHCP configuration by querying the system hostname using <a href="/docs/linux/man/2-uname/">uname</a>(2). This is basically equivalent to `hostname $(hostname)` without having to specify any configuration. Valid values are <i>0</i> and <i>1</i>, the default is <i>1</i>.</p> <h2>TEMPLATE RELATED OPTIONS</h2>
<p><b>allow_any_iface_as_template</b> <i>bool</i></p>
<p>Enable any interface to act as a template for another interface. This is presently the default, but is deprecated. An admin may choose to disable this setting in order to require inheritance from specified templates. Valid values are <i>0</i> and <i>1</i>, the default is <i>1</i>.</p>
<p><b>implicit_template_conversion</b> <i>bool</i></p>
<p>In some legacy configs, a template may be declared as an iface, and ifupdown-ng automatically converts those declarations to a proper template. If this setting is disabled, inheritance will continue to work against non-template interfaces without converting them to a template. Valid values are <i>0</i> and <i>1</i>, the default is <i>1</i>.</p> <h2>COMPATIBILITY RELATED OPTIONS</h2>
<p><b>compat_create_interfaces</b> <i>bool</i></p>
<p>Denotes where or not to create interfaces when compat_* settings are active and it would be necessary to create an interface to be fully compliant. This could happen when inheriting bridge VLAN settings to an interface within a bridges bridge-ports setting but no interface stanza is found. Valid values are <i>0</i> and <i>1</i>, the default is <i>1</i>.</p>
<p>compat_ifupdown2_bridge_ports_inherit_vlans <i>bool</i></p>
<p>In ifupdown2 &lt;bridge-vids&gt; as well as the &lt;bridge-pvid&gt; set on a bridge interface will be inherited by all member ports if not set explicitly. When set to 1 ifupdown-ng behaves the same way and will internally copy both options from the bridge member ports if they are not set on the member port. Valid values are <i>0</i> and <i>1</i>, the default is <i>1</i>.</p> <h2>FILES</h2>
<p>/etc/network/ifupdown-ng.conf</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Maximilian Wilhelm &lt;max@sdn.clinic&gt;</p>
