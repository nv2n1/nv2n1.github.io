---
title: "unl0kr.conf(5)"
name: "unl0kr-conf"
section: "5"
letter: "u"
url: "/docs/linux/man/5-unl0kr-conf/"
description: "UNL0KR – configuration file"
---

<p>UNL0KR – configuration file</p> <h2>DESCRIPTION</h2>
<p>UNL0KR expects a configuration file with options in the following format, with one option/value pair per line:</p>
 <pre>[section]
&lt;option&gt;=&lt;value&gt;</pre> <p>On launch, UNL0KR searches for configuration files in various locations and successively merges all files together into a single configuration. Files are searched for and, if found, merged in the following order:</p> <ul> <li>/usr/share/unl0kr/unl0kr.conf</li> <li>/usr/share/unl0kr/unl0kr.conf.d/ (alphabetically)</li> <li>/etc/unl0kr.conf</li> <li>/etc/unl0kr.conf.d/ (alphabetically)</li> <li>Override files (in supplied order)</li>
</ul> <h2>OPTIONS</h2> <h3>General</h3>
<p><b>animations</b> = &lt;true|false&gt;</p>
<p>Enable or disable animations. Useful for slower devices. Default: false.</p>
<p><b>backend</b> = &lt;fbdev|drm|sdl&gt;</p>
<p>The rendering backend to use. Default: the first compiled backend from the list above.</p>
<p><b>timeout</b> = &lt;value&gt;</p>
<p>The time in seconds before unl0kr will consider the entry a failure and shutdown. Setting timeout to 0 disables this feature. Default: 0.</p> <h3>Keyboard</h3>
<p><b>autohide</b> = &lt;true|false&gt;</p>
<p>Whether to automatically hide the keyboard when a hardware keyboard is detected on launch. Default: true.</p>
<p><b>layout</b> = &lt;us|de|fr|...&gt;</p>
<p>The default layout to use. Can be changed from the UI at runtime. The available options are defined by the available keyboards at build time. Default: us.</p>
<p><b>popovers</b> = &lt;true|false&gt;</p>
<p>Enable or disable key press popovers showing the selected key. Default: true.</p>
<p><b>haptic_feedback</b> = &lt;true|false&gt;</p>
<p>Enable or disable vibrations when pressing keys. Default: true.</p> <h3>Textarea</h3>
<p><b>obscured</b> = &lt;true|false&gt;</p>
<p>Whether the password in the text entry box can be read. Selectable in the UI at runtime. Default: true.</p>
<p><b>bullet</b> = &lt;value&gt;</p>
<p>The character that will be used to obscure the password. Default: bullet.</p> <h3>Theme</h3>
<p><b>default</b> = &lt;adwaita-light|adwaita-dark|breezy-light|breezy-dark|nord-light|nord-dark|pmos-light|pmos-dark&gt;</p>
<p>Selects the default theme on boot. Can be changed at runtime to the alternative theme. Default: breezy-dark.</p>
<p><b>alternative</b> = &lt;breezy-light|breezy-dark|pmos-light|pmos-dark&gt;</p>
<p>Selects the alternative theme which the user can then choose on boot. Default: breezy-light.</p> <h3>Input</h3>
<p><b>keyboard</b> = &lt;true|false&gt;</p>
<p>Enable or disable the use of hardware keyboards. Default: true</p>
<p><b>pointer</b> = &lt;true|false&gt;</p>
<p>Enable or disable the use of a hardware mouse or other pointing device. Default: true.</p>
<p><b>touchscreen</b> = &lt;true|false&gt;</p>
<p>Enable or disable the use of the touchscreen. Default: true.</p> <h3>Quirks</h3>
<p><b>fbdev_force_refresh</b> = &lt;true|false&gt;</p>
<p>If true and using the framebuffer backend, this triggers a display refresh after every draw operation. This has a negative performance impact. Default: false.</p>
<p><b>terminal_prevent_graphics_mode</b> = &lt;true|false&gt;</p>
<p>If true, this avoids setting the terminal into graphics mode. This will show the terminal command prompt. Default: false.</p>
<p><b>terminal_allow_keyboard_input</b> = &lt;true|false&gt;</p>
<p>If true, this avoids turning off terminal keyboard input. This will show your password on the terminal. Default: false.</p> <h2>SEE ALSO</h2>
<p><b>unl0kr</b>(1)</p> <h2>AUTHORS</h2>
<p><b>Undef</b> &lt;debian@undef.tools&gt; <b>Johannes Marbach</b> &lt;n0-0ne@mailbox.org&gt;</p>
