---
title: "WinCommand(1)"
name: "wincommand"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wincommand/"
description: "WinCommand – AfterStep module for choosing and manipulating windows based on patterns"
---

<p><b>WinCommand</b> - AfterStep module for choosing and manipulating windows based on patterns</p>

  <h2>DESCRIPTION</h2>
<p>WinCommand is a command line tool which allows you to select windows based on their name and to then manipulate them in various ways. Actions currently supported are: &quot;center&quot;, &quot;center jump&quot;, &quot;iconify&quot;, &quot;jump&quot;, &quot;kill&quot;, &quot;move&quot;, &quot;resize&quot; and &quot;sendtodesk&quot;.</p>
 <h2>DEFAULTS</h2>
<p>The default pattern is &quot;&quot;, meaning all windows will be selected.</p>
<p>All other default-values depend on the action you would like WinCommand to take. If more than one action is specified, default-values are set depending on the last action specified.</p>
 <h2>ACTIONS</h2>
<dl> 
<dt>center</dt> 
<dd> <p>Place matching windows into the center of the screen.</p>    </dd> 
<dt>center jump:</dt> 
<dd> <p>Places first window that matches into the center of the screen and jumps to it.</p>    </dd> 
<dt>iconify:</dt> 
<dd> <p>Iconifies matching windows.</p>    </dd> 
<dt>jump:</dt> 
<dd> <p>Jumps to the first window which matches.</p>    </dd> 
<dt>kill:</dt> 
<dd> <p>Kills all matching windows.</p>    </dd> 
<dt>move:</dt> 
<dd> <p>Moves all matching windows to x/y. x and y are specified using the -x and -y flags.</p>    </dd> 
<dt>resize:</dt> 
<dd> <p>Resize all matching windows. The two parameters width and height are specified using the -width and -height flags.</p>    </dd> 
<dt>send_to_desk:</dt> 
<dd> <p>Send all matching windows to desk specified with the -new_desk flag.</p>   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-all</dt> 
<dd> <p>Operate on all windows which match the given pattern. This is set by default unless the action is either &quot;jump&quot; or &quot;center jump&quot;.</p>    </dd> 
<dt>-alldesks</dt> 
<dd> <p>Windows on all desks will be taken into account. This is set by default if action is either &quot;jump&quot; or &quot;center jump&quot;.</p>    </dd> 
<dt>-desk</dt> 
<dd> <p>Windows on the whole desk will be taken into account.</p>    </dd> 
<dt>-x/-y</dt> 
<dd> <p>These are required when issuing the move-command.</p>    </dd> 
<dt>-width/-height</dt> 
<dd> <p>These are required whenever you want to resize windows.</p>  <p>Examples WinCommand -pattern term iconify</p> <p>This command will iconify all terminals. Since the specified pattern is a regular expression, something like this also works:</p> <p>WinCommand -pattern &quot;(term)|(moz)&quot; iconify</p> <p>This will iconify all terminals and mozilla-browser windows.</p> <p>WinCommand -pattern xmm jump</p> <p>will jump to your xmms. In this situation, it's far more advisable to use GWCommand though.</p>  <p>It is probably not a good idea to delete windows while windows are being arranged.</p>  </dd>
</dl>
