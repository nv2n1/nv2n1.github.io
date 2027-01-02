---
title: "rabbit-slide(1)"
name: "rabbit-slide"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rabbit-slide/"
description: "rabbit-slide – Template generator for Rabbit"
---

<p>rabbit-slide – Template generator for Rabbit</p> <h2>SYNOPSIS</h2>
<pre><code>rabbit-slide COMMAND [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>e.g.: rabbit-slide new \</dd>
</dl>
<p><b>--id</b> rubykaigi2012 \</p>
<p><b>--base-name</b> rabbit-introduction \</p>
<p><b>--markup-language</b> rd \</p>
<p><b>--name</b> &quot;Kouhei Sutou&quot; \</p>
<p><b>--email</b> kou@cozmixng.org \</p>
<p><b>--rubygems-user</b> kou \</p>
<p><b>--slideshare-user</b> kou \</p>
<p><b>--speaker-deck-user</b> kou</p>
<p>COMMAND</p>
<dl> 
<dt>new:</dt> 
<dd>create a new slide</dd>
<dd>change: change an existing slide</dd></dl>
<p>User interface</p>
<dl> 
<dt><b>--no-use-gui</b></dt> 
<dd>Don't use GUI</dd>
</dl>
<p>Slide information</p>
<dl> 
<dt><b>--id</b>=<i>ID</i></dt> 
<dd>Slide ID (e.g.: <b>--id</b>=<i>rubykaigi2012</i>) (must)</dd> 
<dt><b>--base-name</b>=<i>NAME</i></dt> 
<dd>Base name for the slide source file and generated PDF file (e.g.: <b>--base-name</b>=<i>rabbit-introduction</i>) (must)</dd> 
<dt><b>--markup-language</b>=<i>LANGUAGE</i></dt> 
<dd>Markup language for the new slide (e.g.: <b>--markup-language</b>=<i>rd</i>) (available markup languages: [markdown, rd, hiki, pdf]) (default: rd) (optional)</dd> 
<dt><b>--title</b>=<i>TITLE</i></dt> 
<dd>Title of the new slide (e.g.: <b>--title=</b>&quot;Rabbit Introduction&quot;) (optional)</dd> 
<dt><b>--licenses</b>=<i>LICENSE</i>,LICENSE,...</dt> 
<dd>License of the new slide (e.g.: <b>--licenses</b>=<i>CC-BY-SA-4</i>.0,GFDL-1.3-or-later) (optional)</dd> 
<dt><b>--tags</b>=<i>TAG</i>,TAG,...</dt> 
<dd>Tags of the new slide (e.g.: <b>--tags</b>=<i>rabbit</i>,presentation,ruby) (optional)</dd> 
<dt><b>--allotted-time</b>=<i>TIME</i></dt> 
<dd>Allotted time in presentaion (e.g.: <b>--allotted-time</b>=<i>5m</i>) (optional)</dd> 
<dt><b>--presentation-date</b>=<i>DATE</i></dt> 
<dd>Presentation date with the new slide (e.g.: <b>--presentation-date</b>=<i>2012-06-29</i>) (optional)</dd> 
<dt><b>--presentation-start-time</b>=<i>TIME</i></dt> 
<dd>Presentation start time (e.g.: <b>--presentation-start-time</b>=<i>2012-06-29T10</i>:30:00+0900) (optional)</dd> 
<dt><b>--presentation-end-time</b>=<i>TIME</i> Presentation end time</dt> 
<dd>(e.g.: <b>--presentation-end-time</b>=<i>2012-06-29T11</i>:00:00+0900) (optional)</dd>
</dl>
<p>Your information</p>
<dl> 
<dt><b>--name</b>=<i>NAME</i></dt> 
<dd>Author name of the new slide (e.g.: <b>--name=</b>&quot;Kouhei Sutou&quot;) (default: ????????? ??????/Youhei SASAKI) (optional)</dd> 
<dt><b>--email</b>=<i>EMAIL</i></dt> 
<dd>Author e-mail of the new slide (e.g.: <b>--email</b>=<i>kou</i>@cozmixng.org) (default: uwabami@debian.or.jp) (optional)</dd> 
<dt><b>--rubygems-user</b>=<i>USER</i></dt> 
<dd>Account for RubyGems.org It is used to publish your slide to RubyGems.org (e.g.: <b>--rubygems-user</b>=<i>kou</i>) (default: sasakyh) (optional)</dd> 
<dt><b>--slideshare-user</b>=<i>USER</i></dt> 
<dd>Account for SlideShare It is used to publish your slide to SlideShare (e.g.: <b>--slideshare-user</b>=<i>kou</i>) (default: uwabami) (optional)</dd> 
<dt><b>--speaker-deck-user</b>=<i>USER</i></dt> 
<dd>Account for Speaker Deck It is used to publish your slide to Speaker Deck (e.g.: <b>--speaker-deck-user</b>=<i>kou</i>) (default: uwabami) (optional)</dd>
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
