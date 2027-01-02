---
title: "waybar-menu(5)"
name: "waybar-menu"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-menu/"
description: "waybar – menu property"
---

<p>waybar – menu property</p> <h2>OVERVIEW</h2>
<p>Some modules support a 'menu', which allows to have a popup menu when a defined click is done over the module.</p> <h2>PROPERTIES</h2>
<p>A module that implements a 'menu' needs 3 properties defined in its config :</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu. The possibles actions are :</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td><b>on-click</b></td> <td>When you left-click on the module</td> </tr> <tr> <td><b>on-click-release</b></td> <td>When you release left button on the module</td> </tr> <tr> <td><b>on-double-click</b></td> <td>When you double left click on the module</td> </tr> <tr> <td><b>on-triple-click</b></td> <td>When you triple left click on the module</td> </tr> <tr> <td><b>on-click-middle</b></td> <td>When you middle click on the module using mousewheel</td> </tr> <tr> <td><b>on-click-middle-release</b></td> <td>When you release mousewheel button on the module</td> </tr> <tr> <td><b>on-double-click-middle</b></td> <td>When you double middle click on the module</td> </tr> <tr> <td><b>on-triple-click-middle</b></td> <td>When you triple middle click on the module</td> </tr> <tr> <td><b>on-click-right</b></td> <td>When you right click on the module using</td> </tr> <tr> <td><b>on-click-right-release</b></td> <td>When you release right button on the module</td> </tr> <tr> <td><b>on-double-click-right</b></td> <td>When you double right click on the module</td> </tr> <tr> <td><b>on-triple-click-right</b></td> <td>When you triple middle click on the module</td> </tr> <tr> <td><b>on-click-backward</b></td> <td>When you click on the module using mouse backward button</td> </tr> <tr> <td><b>on-click-backward-release</b></td> <td>When you release mouse backward button on the module</td> </tr> <tr> <td><b>on-double-click-backward</b></td> <td>When you double click on the module using mouse backward button</td> </tr> <tr> <td><b>on-triple-click-backward</b></td> <td>When you triple click on the module using mouse backawrd button</td> </tr> <tr> <td><b>on-click-forward</b></td> <td>When you click on the module using mouse forward button</td> </tr> <tr> <td><b>on-click-forward-release</b></td> <td>When you release mouse forward button on the module</td> </tr> <tr> <td><b>on-double-click-forward</b></td> <td>When you double click on the module using mouse forward button</td> </tr> <tr> <td><b>on-triple-click-forward</b></td> <td>When you triple click on the module using mouse forward button</td> </tr>
</table>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b>.</p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu. The identifiers of</p>
<p>each actions needs to exists as an id in the 'menu-file' for it to be linked properly.</p> <h2>MENU-FILE</h2>
<p>The menu-file is an `.xml` file representing a GtkBuilder. Documentation for it can be found here : https://docs.gtk.org/gtk4/class.Builder.html</p>
<p>Here, it needs to have an element of type GtkMenu with id &quot;menu&quot;. Eeach actions in <b>menu-actions</b> are linked to elements in the <b>menu-file</b> file by the id of the elements.</p> <h2>EXAMPLE</h2>
<p>Module config :</p> <pre>&quot;custom/power&quot;: {
	&quot;format&quot; : &quot;⏻ &quot;,
	&quot;tooltip&quot;: false,
	&quot;menu&quot;: &quot;on-click&quot;,
	&quot;menu-file&quot;: &quot;~/.config/waybar/power_menu.xml&quot;,
	&quot;menu-actions&quot;: {
		&quot;shutdown&quot;: &quot;shutdown&quot;,
		&quot;reboot&quot;: &quot;reboot&quot;,
		&quot;suspend&quot;: &quot;systemctl suspend&quot;,
		&quot;hibernate&quot;: &quot;systemctl hibernate&quot;,
	},
},</pre> <p>~/.config/waybar/power_menu.xml :</p> <pre>&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
&lt;interface&gt;
  &lt;object class=&quot;GtkMenu&quot; id=&quot;menu&quot;&gt;
		&lt;child&gt;
			&lt;object class=&quot;GtkMenuItem&quot; id=&quot;suspend&quot;&gt;
				&lt;property name=&quot;label&quot;&gt;Suspend&lt;/property&gt;
			&lt;/object&gt;
		&lt;/child&gt;
		&lt;child&gt;
			&lt;object class=&quot;GtkMenuItem&quot; id=&quot;hibernate&quot;&gt;
				&lt;property name=&quot;label&quot;&gt;Hibernate&lt;/property&gt;
			&lt;/object&gt;
		&lt;/child&gt;
    &lt;child&gt;
			&lt;object class=&quot;GtkMenuItem&quot; id=&quot;shutdown&quot;&gt;
				&lt;property name=&quot;label&quot;&gt;Shutdown&lt;/property&gt;
			&lt;/object&gt;
    &lt;/child&gt;
    &lt;child&gt;
      &lt;object class=&quot;GtkSeparatorMenuItem&quot; id=&quot;delimiter1&quot;/&gt;
    &lt;/child&gt;
    &lt;child&gt;
			&lt;object class=&quot;GtkMenuItem&quot; id=&quot;reboot&quot;&gt;
				&lt;property name=&quot;label&quot;&gt;Reboot&lt;/property&gt;
			&lt;/object&gt;
    &lt;/child&gt;
  &lt;/object&gt;
&lt;/interface&gt;</pre> <h2>STYLING MENUS</h2>
<dl> 
<dt>•</dt> 
<dd><b>menu</b> Style for the menu</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>menuitem</b> Style for items in the menu</dd>
</dl> <h2>EXAMPLE:</h2> <pre>menu {
	border-radius: 15px;
	background: #161320;
	color: #B5E8E0;
}
menuitem {
	border-radius: 15px;
}</pre>
