---
title: "tk_optionMenu(3)"
name: "tk_optionmenu"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_optionmenu/"
description: "tk_optionMenu – Create an option menubutton and its menu"
---

<p>tk_optionMenu – Create an option menubutton and its menu</p> <h2>SYNOPSIS</h2>
<p>tk_optionMenu pathName varName value ?value value ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This procedure creates an option menubutton whose name is <i>pathName</i>, plus an associated menu. Together they allow the user to select one of the values given by the <i>value</i> arguments. The current value will be stored in the global variable whose name is given by <i>varName</i> and it will also be displayed as the label in the option menubutton. The user can click on the menubutton to display a menu containing all of the <i>value</i>s and thereby select a new value. Once a new value is selected, it will be stored in the variable and appear in the option menubutton. The current value can also be changed by setting the variable.</p>
<p>The return value from <b>tk_optionMenu</b> is the name of the menu associated with <i>pathName</i>, so that the caller can change its configuration options or manipulate it in other ways.</p> <h2>EXAMPLE</h2> <pre>tk_optionMenu .foo myVar Foo Bar Boo Spong Wibble
pack .foo</pre> <h2>KEYWORDS</h2>
<p>option menu</p>
