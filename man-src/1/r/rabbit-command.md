---
title: "rabbit-command(1)"
name: "rabbit-command"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rabbit-command/"
description: "rabbit-command – commandline utility for Rabbit"
---

<p>rabbit-command – commandline utility for Rabbit</p> <h2>SYNOPSIS</h2>
<pre><code>rabbit-command [options]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>--rabbit-uri</b>=<i>URI</i></dt> 
<dd>Specify Rabbit's dRuby URI as [URI]. (druby://127.0.0.1:10101)</dd>
</dl>
<p>Move commands</p>
<dl> 
<dt><b>--previous</b></dt> 
<dd>Move to previous</dd> 
<dt><b>--next</b></dt> 
<dd>Move to next</dd> 
<dt><b>--previous-slide</b></dt> 
<dd>Move to the previous slide</dd> 
<dt><b>--next-slide</b></dt> 
<dd>Move to the next slide</dd> 
<dt><b>--first-slide</b></dt> 
<dd>Move to the first slide</dd> 
<dt><b>--last-slide</b></dt> 
<dd>Move to the last slide</dd> 
<dt><b>--jump-to</b>=<i>N</i></dt> 
<dd>Move to the Nth slide</dd>
</dl>
<p>Get commands</p>
<dl> 
<dt><b>--source</b></dt> 
<dd>Show source</dd> 
<dt><b>--current-slide-rd</b></dt> 
<dd>Show the current slide source as RD</dd>
</dl>
<p>Control commands</p>
<dl> 
<dt><b>--toggle-fullscreen</b></dt> 
<dd>Toggle fullscreen</dd> 
<dt><b>--toggle-index-mode</b></dt> 
<dd>Toggle index mode</dd> 
<dt><b>--toggle-whiteout</b></dt> 
<dd>Toggle whiteout</dd> 
<dt><b>--toggle-blackout</b></dt> 
<dd>Toggle blackout</dd> 
<dt><b>--quit</b></dt> 
<dd>Quit</dd>
</dl>
<p>Common options</p>
<dl> 
<dt><b>--options-file</b>=<i>FILE</i></dt> 
<dd>Load options from FILE. (none)</dd> 
<dt><b>--locale-dir</b>=<i>DIR</i></dt> 
<dd>Specify locale dir as [DIR]. (auto)</dd> 
<dt><b>--logger-type</b>=<i>TYPE</i></dt> 
<dd>Specify logger type as [TYPE]. Select from [gui, stderr]. (STDERR)</dd> 
<dt><b>--log-level</b>=<i>LEVEL</i></dt> 
<dd>Specify log level as [LEVEL]. Select from [debug, info, warning, error, fatal, unknown]. (info)</dd> 
<dt><b>--help</b></dt> 
<dd>Show this message.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version.</dd>
</dl>
