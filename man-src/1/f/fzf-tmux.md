---
title: "fzf-tmux(1)"
name: "fzf-tmux"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fzf-tmux/"
description: "fzf-tmux – open fzf in tmux split pane"
---

<p>fzf-tmux – open fzf in tmux split pane</p>
 <h2>SYNOPSIS</h2>
<pre><code>fzf-tmux [LAYOUT OPTIONS] [--] [FZF
  OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>fzf-tmux is a wrapper script for fzf that opens fzf in a tmux split pane or in a tmux popup window. It is designed to work just like fzf except that it does not take up the whole screen. You can safely use fzf-tmux instead of fzf in your scripts as the extra options will be silently ignored if you're not on tmux.</p>
 <h2>LAYOUT OPTIONS</h2>
<p>(default layout: <b>-d 50%</b>)</p>
 <h3>Popup window</h3>
<p>(requires tmux 3.2 or above)</p>
<dl> 
<dt><b>-p [WIDTH[%][,HEIGHT[%]]]</b></dt> 
 
<dt><b>-w WIDTH[%]</b></dt> 
 
<dt><b>-h WIDTH[%]</b></dt> 
 
<dt><b>-x COL</b></dt> 
 
<dt><b>-y ROW</b></dt> 

</dl> <h3>Split pane</h3>
<dl> 
<dt><b>-u [height[%]]</b></dt> 
<dd>Split above (up)</dd> 
<dt><b>-d [height[%]]</b></dt> 
<dd>Split below (down)</dd> 
<dt><b>-l [width[%]]</b></dt> 
<dd>Split left</dd> 
<dt><b>-r [width[%]]</b></dt> 
<dd>Split right</dd>
</dl>
