---
title: "urxvt-font-size(1)"
name: "urxvt-font-size"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-font-size/"
description: "font-size – interactive font size setter"
---

<p>font-size – interactive font size setter</p> <h2>USAGE</h2>
<p>Put the font-size script into $HOME/.urxvt/ext/ and add it to the list of enabled perl-extensions in ~/.Xresources:</p>

<pre>  URxvt.perl-ext-common: ...,font-size
</pre>
<p>The extension automatically binds Ctrl++ to the 'increase' function, Ctrl+- to 'decrease', and Ctrl+0 to 'reset'. To use the other available functions or change the keys, add some keybindings of your own:</p>

<pre>  URxvt.keysym.C-Up:     font-size:increase
  URxvt.keysym.C-Down:   font-size:decrease
  URxvt.keysym.C-S-Up:   font-size:incglobal
  URxvt.keysym.C-S-Down: font-size:decglobal
  URxvt.keysym.C-equal:  font-size:reset
  URxvt.keysym.C-slash:  font-size:show
</pre>
<p>Note that for urxvt versions older than 9.21 the resources have to look like this:</p>

<pre>  URxvt.keysym.C-Up:     perl:font-size:increase
  URxvt.keysym.C-Down:   perl:font-size:decrease
  URxvt.keysym.C-S-Up:   perl:font-size:incglobal
  URxvt.keysym.C-S-Down: perl:font-size:decglobal
  URxvt.keysym.C-equal:  perl:font-size:reset
  URxvt.keysym.C-slash:  perl:font-size:show
</pre>
<p>Supported functions:</p>
<ul> <li>increase/decrease:  <pre>      increase or decrease the font size of the current terminal.
    </pre> </li> <li>incglobal/decglobal:  <pre>      same as above and also adjust the X server values so all newly
      started terminals will use the same fontsize.
    </pre> </li> <li>incsave/decsave:  <pre>      same as incglobal/decglobal and also modify the ~/.Xresources
      file so the changed font sizes will persist over a restart of
      the X server or a reboot.
    </pre> </li> <li>reset:  <pre>      reset the font size to the value of the resource when starting
      the terminal.
    </pre> </li> <li>show  <pre>      show the current value of the 'font' resource in a popup.
    </pre> </li>
</ul>
<p>You can also change the step size that the script will use to increase the font size:</p>

<pre>  URxvt.font-size.step: 4
</pre>
<p>The default step size is 1. This means that with this setting a size change sequence would be for example 8-&gt;12-&gt;16-&gt;20 instead of 8-&gt;9-&gt;10-&gt;11-&gt;12 etc. Please note that many X11 fonts are only available in specific sizes, though, and odd sizes are often not available, resulting in an effective step size of 2 instead of 1 in that case.</p>
