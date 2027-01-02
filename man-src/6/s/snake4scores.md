---
title: "snake4scores(6)"
name: "snake4scores"
section: "6"
letter: "s"
url: "/docs/linux/man/6-snake4scores/"
description: "snake4, snake4scores – Game starring a fruit-eating snake."
---

<p>snake4, snake4scores – Game starring a fruit-eating snake.</p>
 <h2>SYNOPSIS</h2>
<p>snake4 [-hHV] [-M file] [--help] [--highscores] [--version] [--merge-highscores=file]</p><p>snake4scores</p><h2>DESCRIPTION</h2>
<p>The <b>snake4</b> program is my fourth implementation of the snake game, written for Unix and X11. Previous versions were written for MS-DOS.</p>
<p>Move the snake around the screen and eat food. The snake grows in length as you eat. Avoid hitting the fence, eating lethal mushrooms and rotten food, and biting your own tail.</p>
<p>Now and then a slim-pill will bounce around. If you eat this, you will get shorter, and you will gain bonus points for every length you loose. The bonus is also given when a round is over.</p>
<p>When food starts blinking, it's about to rot. Rotten food is poisonous, and thus uneatable. As long as it blinks, it can still be eaten.</p>
<p>Oh, yes - I almost forgot: You may be visited by the evil headbanger. Take my advice and run away from him before he hits you in the head! He won't stay long.</p>
<p>The keys used to control the game are given at startup.</p>
<p><b>snake4</b> features a site-wide highscore file. The file contains the top 200 users. Each user may appear once only in the highscore table.</p>
<p>For technical reasons, <b>snake4</b> connects to the X11 server before parsing options. This makes it impossible to eg. browse the highscore table using -H if no server is available. To be able to see the scores in such a case, <b>snake4scores</b> produces the same output as <b>snake4</b> with option -H, but does no attempt on connecting to the X11 server.</p>
 <h3>OPTIONS</h3>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Print a usage message on standard output, and exit successfully.  </dd> 
<dt><i>-H, --highscores</i></dt> 
<dd>Dump the highscore list to standard output, and exit successfully. Starting <b>snake4</b> with the name <b>snake4score</b> does the same thing, without first connecting to the X11 server. Note that this will possibly print more entries than the 20 or so that will fit within the game startup screen.  </dd> 
<dt><i>-V, --version</i></dt> 
<dd>Print version information on standard output, then exit successfully.  </dd> 
<dt><i>-M, --merge-highscores=file</i></dt> 
<dd>Merge separate highscore file <i>file</i> into the default highscore file, and exit successfully. Displays the new highscore table. This option is for the game owner or root only.  </dd>
</dl> <h2>X11 OPTIONS</h2>
<p>In addition to the above mentioned options, <b>snake4</b> accepts the standard X11 toolkit options.</p>
 <h2>AUTHOR</h2>
<p>Sverre H. Huseby &lt;shh@thathost.com&gt;.</p>
