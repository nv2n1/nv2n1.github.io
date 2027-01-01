---
title: "Tk::WinPhoto(3)"
name: "tk-winphoto"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-winphoto/"
description: "Tk::WinPhoto – Load a Photo image from a window"
---

<p>Tk::WinPhoto – Load a Photo image from a window</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tk;
  use Tk::WinPhoto;
  my $image = $mw-&gt;Photo(-format =&gt; 'Window', -data =&gt; oct($mw-&gt;id));
  $image-&gt;write($path_name, -format =&gt; 'BMP|PPM|XPM');</code></pre><h2>DESCRIPTION</h2>
<p>This is an extension for Tk800.* which will load a Photo image from a snapshot of an X window specified by the -data option.</p>
<p>The window must exist and be visible. Because the code allows you to capture windows not owned by Tk it does not attempt to enforce this. If you are capturing one of Tk's windows then use &quot;$w-&gt;update&quot;.</p>
<p>If window is mapped, but obscured by other windows then what is captured is the rectangle the window would occupy. This can be considered a feature. For Tk-owned windows &quot;$w-&gt;raise&quot; can used to bring window forward.</p>
<p>Once the Photo is loaded it can be saved using &quot;$image-&gt;write(-format =&gt; ...)&quot; using any of formats which support writing.</p> <h2>AUTHOR</h2>
<p>Nick Ing-Simmons &lt;nick@ni-s.u-net.com&gt;</p>
