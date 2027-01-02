---
title: "pekwm_dialog(1)"
name: "pekwm_dialog"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pekwm_dialog/"
description: "pekwm_dialog – a xmessage inspired dialog application"
---

<p>pekwm_dialog – a xmessage inspired dialog application</p>

 <h2>SYNOPSIS</h2>
<pre><code>pekwm_dialog [--display] message</code></pre><h2>DESCRIPTION</h2>
<p>pekwm_dialog presents a simple dialog with a title, image, message text and a button for each options specified. If no options are specified the dialog will have an Ok button.</p>

<p>The caller can identify which options was selected by checking the exit code of the application. The first option will exit with status code 0, next with 1 and so on.</p>

<p>Given this behavior it is recommended to have ok as the first option and then cancel as the second and then further options. This caters for standard exit code 0 on ok, and cancel would give the same exit code as on errors.</p>

<p>The illustration below depicts the layout of dialog elements:</p>

 
<pre>--------------------------------------------
| TITLE                                    |
--------------------------------------------
|                                          |
| Image if any is displayed here           |
|                                          |
--------------------------------------------
| Message text goes here                   |
|                                          |
--------------------------------------------
|           [Option1] [Option2]            |
--------------------------------------------
</pre> 
 <h2>OPTIONS</h2>
<p><b>--help</b> Show help information.</p>

<p><b>--display</b> <i>DISPLAY</i> Connect to DISPLAY instead of DISPLAY set in environment.</p>

<p><b>--geometry</b> <i>GEOMETRY</i> Geometry of window, default is 200x50 expanding for image size.</p>

<p><b>--image</b> <i>IMAGE</i> Path to image to display.</p>

<p><b>--option</b> <i>STRING</i> Option title, multiple options are supported.</p>

<p><b>--title</b> <i>STRING</i> Title string.</p>
