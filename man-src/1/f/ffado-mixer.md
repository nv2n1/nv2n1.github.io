---

title: "ffado-mixer(1)"
name: "ffado-mixer"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffado-mixer/"
description: "ffado-mixer – a graphical front-end for the FFADO mixer DBus controls exposed by ffado-dbus-server."
---

<p>ffado-mixer – a graphical front-end for the FFADO mixer DBus controls exposed by ffado-dbus-server.</p> <h2>SYNOPSIS</h2>
<p>ffado-mixer [options]</p><p>Available options: [-b]</p><h2>DESCRIPTION</h2>
<p><b>ffado-mixer</b> presents a graphical application allowing a FFADO device to be controlled. The extent of the control is determined by the level of support for the device in FFADO and in <b>ffado-dbus-server.</b> Typical controls offered by <b>ffado-mixer</b> include faders for the on-board mixer, phantom power control, mode switches and so on.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Do not query ffado-dbus-server for an active interface. Instead, create an instance of a mixer for every supported interface as defined in FFADO's &quot;configuration&quot; file with stubs providing placeholder values in place of settings obtained from the interface. This is primarily to assist with debugging.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffado-dbus-server/">ffado-dbus-server</a></b>(1)</p>
