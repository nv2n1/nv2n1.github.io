---
title: "dclock(1)"
name: "dclock"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dclock/"
description: "dclock – digital clock"
---

<p>dclock – digital clock</p> <h2>SYNOPSIS</h2>
<pre><code>dclock [ -cmjd ] [ -sslant ] [ -tthickness ] [ -frate ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Dclock</i> displays a scalable digital clock. The time is updated from the local host clock every minute as a background process. The current date is displayed across the top of the window in the format</p>
<dl> 
<dt>Sat Aug 16 1986</dt> 

</dl>
<p>(or some subset of such if there's not enough room). Options to control the clock's appearance, size and placement are as follows:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Display in 12-hour format (“<i>c</i>ivilian” time) — the default.</dd> 
<dt><b>-m</b></dt> 
<dd>Display in 24-hour format (“<i>m</i>ilitary” time).</dd> 
<dt><b>-j</b></dt> 
<dd>“<i>J</i>ohn's flag.” Puts a tail on the digit `9'.</dd> 
<dt><b>-d</b></dt> 
<dd>Do <i>not</i> display the current <i>d</i>ate across the top of the clock view.</dd> 
<dt><b>-b</b></dt> 
<dd>Display a <i>b</i>order (horizontal line) between the date string and the time display.</dd> 
<dt><b>-T</b></dt> 
<dd>Do <i>not</i> display the <i>T</i>ime in the clock view (leaving just the date).</dd> 
<dt><b>-s</b><i>slant</i></dt> 
<dd>Set the <i>slant</i> of the digits. A <i>slant</i> of 100 (the maximum) corresponds to a slant of one digit width. A <i>slant</i> of 0 (the minimum) is vertical. Default is <b>-s30</b>. A special form is <b>-s</b>, which is equivalent to <b>-s0</b>.</dd> 
<dt><b>-t</b><i>thickness</i></dt> 
<dd>Set the <i>thickness</i> of the digit segments. Allowable values are between 5 and 25. A <i>thickness</i> of 25 results in segments which are one quarter (25%) of the digit width. Default is <b>-t15</b>.</dd> 
<dt><b>-f</b><i>rate</i></dt> 
<dd>Set the <i>rate</i> at which the segments fade when the time changes. A value of 0 is fastest and 4 is slowest. Default is <b>-f4</b>. A special form is <b>-f</b>, which is equivalent to <b>-f0</b>.</dd>
</dl>
<p>To exit <i>dclock</i>, type a `q' in the window.</p>
