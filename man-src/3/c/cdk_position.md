---

title: "cdk_position(3)"
name: "cdk_position"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cdk_position/"
description: "cdk_position – Cdk widget positioning key-bindings"
---

<p>cdk_position – <i>Cdk</i> widget positioning key-bindings</p> <h2>SYNOPSIS</h2>
<pre><code>Position methods for the Cdk widgets allow the user to move the widget around the screen via the cursor/keypad keys.</code></pre><h2>DESCRIPTION</h2>
<p>The following key bindings can be used to move the widget around the screen.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Up Arrow</td> <td>Moves the widget up one row.</td> </tr> <tr> <td>Down Arrow</td> <td>Moves the widget down one row.</td> </tr> <tr> <td>Left Arrow</td> <td>Moves the widget left one column</td> </tr> <tr> <td>Right Arrow</td> <td>Moves the widget right one column</td> </tr> <tr> <td>1</td> <td>Moves the widget down one row and left one column.</td> </tr> <tr> <td>2</td> <td>Moves the widget down one row.</td> </tr> <tr> <td>3</td> <td>Moves the widget down one row and right one column.</td> </tr> <tr> <td>4</td> <td>Moves the widget left one column</td> </tr> <tr> <td>5</td> <td>Centers the widget both vertically and horizontally.</td> </tr> <tr> <td>6</td> <td>Moves the widget right one column</td> </tr> <tr> <td>7</td> <td>Moves the widget up one row and left one column.</td> </tr> <tr> <td>8</td> <td>Moves the widget up one row.</td> </tr> <tr> <td>9</td> <td>Moves the widget up one row and right one column.</td> </tr> <tr> <td>t</td> <td>Moves the widget to the top of the screen.</td> </tr> <tr> <td>b</td> <td>Moves the widget to the bottom of the screen.</td> </tr> <tr> <td>l</td> <td>Moves the widget to the left of the screen.</td> </tr> <tr> <td>r</td> <td>Moves the widget to the right of the screen.</td> </tr> <tr> <td>c</td> <td>Centers the widget between the left and right of the window.</td> </tr> <tr> <td>C</td> <td>Centers the widget between the top and bottom of the window.</td> </tr> <tr> <td>Escape</td> <td>Returns the widget to its original position.</td> </tr> <tr style="border-bottom-style: double;"> <td>Return</td> <td>Exits the function and leaves the widgetwhere it was.</td> </tr>
</table>
<p>The numbers 0-9 are chosen to correspond to the numeric keypad on your terminal. Cdk does not handle the application mode keypad control sequences, since those are not defined via terminfo. To use the numeric keypad you should ensure that it is in normal (or NumLock) mode.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>
