---
title: "ceferinoeditor(6)"
name: "ceferinoeditor"
section: "6"
letter: "c"
url: "/docs/linux/man/6-ceferinoeditor/"
description: "ceferino – action game similar to Super Pang"
---

<p>ceferino – action game similar to Super Pang</p> <h2>SYNOPSIS</h2>
<pre><code>ceferino ceferinosetup ceferinoeditor</code></pre><h2>DESCRIPTION</h2>
<p>The game is similar to 'Super Pang'.</p>
<p>You are attacked by little green balls which are bouncing around and which you have to destroy with your knife. Your knife, however, is limited to being thrown upwards, so you have to get under the balls to destroy them.</p>
<p>Even worse, if you destroy a large ball, it doesn't just vanish, but breaks apart into two smaller balls. Levels consist of little platforms connected by ladders, so you can go up and down or find cover if needed.</p> <h2>USAGE</h2>
<p><b>ceferinosetup</b></p>
<p>With this program you can configure the game options: video mode, full screen or windowed mode, music and sounds. The configuration is stored in $HOME/.ceferino</p>
<p>You can move through the menu using the arrow keys, return and space.</p>
<p><b>ceferino</b></p>
<p>This command allows to run the game. It will get the game options from $HOME/.ceferino and, after a brief introduction, will present a menu in which you can select a new game and some other things.</p>
<p>During the game, you can use the following keys: <br/> Left Arrow - Move Left <br/> Right Arrow - Move Right <br/> x - Throw a knife <br/> z and c - Roll on the floor <br/> Up Arrow - Climb Stairs <br/> Down Arrow - Crouch</p>
<p>The purpose of the game is to destroy all the balls and go up levels without being killed.</p>
<p>The highest scores are stored in $HOME/.ceferinomarcas</p>
<p><b>ceferinoeditor</b></p>
<p>With this program you can edit the levels of the game. The data describing the new levels will be stored in $HOME/.ceferinoniveles.map</p>
<p>You can use the mouse to modify the map.</p> <h2>AUTHORS</h2>
<p>The game has been written by LosersJuegos ( see http://www.losersjuegos.com.ar/ ): <br/> - Hugo Ruscitti &lt;hugoruscitti@yahoo.com.ar&gt; <br/> - Walter Velazquez &lt;wgv_tattoo@yahoo.com.ar&gt; <br/> - Gabriel Valentin &lt;vcgdebian@yahoo.com.ar&gt;</p>
<p>This manual page was written for the Debian GNU/Linux system by Miriam Ruiz &lt;little_miry@yahoo.es&gt; (but may be used by others, of course)</p>
