---
title: "sopwith-mission(5)"
name: "sopwith-mission"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sopwith-mission/"
description: ".sop – Sopwith mission format"
---

<p> .sop – Sopwith mission format</p> <h2>DESCRIPTION</h2>
<p>The Sopwith mission format allows <b>sopwith</b>(6) to load custom user-defined levels and other modifications to the game. The files use <a href="https://github.com/fragglet/yocton">Yocton</a> as their basic format.</p>
<p>Each .sop file can contain three different sections:</p>
<dl> 
<dt><b>level</b></dt> 
<dd>This section contains level data. If present, the game's level is replaced with an entirely new level defined within this section. See <b>LEVEL SECTION</b> below.</dd> 
<dt><b>symbols</b></dt> 
<dd>This section allows the game's symbols (sprites) to be replaced. This allows graphical modifications to the game. See <b>SYMBOLS SECTION</b> below.</dd> 
<dt><b>sounds</b></dt> 
<dd>This section allows the game's music to be replaced. See <b>SOUNDS SECTION</b> below.</dd>
</dl> <h2>LEVEL SECTION</h2>
<p>The <b>level</b> section allows a complete new level to be defined. At present only a single level can be defined, although this may change in the future. Each level contains two types of subsection: <b>ground</b>, which defines the level's terrain, and multiple <b>object</b> sections, each of which defines an in-game object.</p>
<p>The <b>ground</b> subsection is a list of decimal integer values that describe the level's terrain. Each value is defined through a Yocton property named <b>_</b>. Values should be in the range 16-199, and there should be a minimum of 320 (ie. one screen's worth). The following is an example:</p>

<pre>  ground {
    _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
    ...
  }
</pre>
<p>Each <b>object</b> subsection defines an object that appears in the level. The following is an example:</p>

<pre>  object {
    type: PLANE
    x: 30
    orient: 0
    territory_l: 0
    territory_r: 0
    faction: PLAYER1
  }
</pre>
<p>As seen, each object has a number of different properties:</p>
<dl> 
<dt><b>type</b></dt> 
<dd>See <b>OBJECT TYPES</b> below.</dd> 
<dt><b>x</b></dt> 
<dd>The X coordinate within the level where the object appears. The Y coordinate is set automatically depending on the object type and can not be specified.</dd> 
<dt><b>orient</b></dt> 
<dd>For planes, defines the direction in which planes face: 0 (right) or 1 (left). For ground targets, this controls the type of ground target; see <b>TARGET</b> <b>TYPES</b> below.</dd> 
<dt><b>faction</b></dt> 
<dd>Specifies the faction to which the object belongs. See <b>FACTIONS</b> below.</dd> 
<dt><b>transform</b></dt> 
<dd>For ground targets, this specifies a &quot;transformation&quot; to apply to the symbol. Eight different transformations are supported: 0 (no transformation); 1 (rotate 90 degrees counterclockwise); 2 (rotate upside-down); 3 (rotate 90 degrees clockwise); 4 (flip vertically); 5 (mirror, then rotate 90 degrees counterclockwise); 6 (mirror); 7 (mirror and then rotate 90 degrees clockwise). If you want to see an Ox do a headstand, this is the property to use, although it's more likely you'll want to use it to make tanks face the right direction.</dd> 
<dt><b>territory_l</b></dt> 
<dd>For planes, the left boundary of the range of the level the plane defends.</dd> 
<dt><b>territory_r</b></dt> 
<dd>For planes, the right boundary of the range of the level the plane defends.</dd>
</dl>
<p>The following is an example of a minimal <b>level</b> section that just contains a flat ground with no objects other than the player's plane:</p>

<pre>  level {
    object {
      type: PLANE
      x: 30
      orient: 0
      territory_l: 0
      territory_r: 0
      faction: PLAYER1
    }
    ground {
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
      _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64 _: 64
    }
  }
</pre> <h2>OBJECT TYPES</h2>
<p>The following object types can appear in a level:</p>
<dl> 
<dt><b>PLANE</b></dt> 
<dd>Defines either a player or computer-controlled plane. The <b>faction</b> property controls whether it is a human player or computer-controlled player; see <b>FACTIONS</b> below. Computer-controlled planes will defend their &quot;territory&quot;, the range of which is defined by the <b>territory_l</b> and <b>territory_r</b> properties. If the player enters this territory, they will take off from their base and attack.</dd> 
<dt><b>TARGET</b></dt> 
<dd>A ground target. The value of the <b>orient</b> property defines the type of target, see <b>TARGET TYPES</b> below. The value of the <b>faction</b> property specifies the faction to which the target belongs. When one player destroys all targets owned by all enemy factions, the game advances to the next level.</dd> 
<dt><b>BALLOON</b></dt> 
<dd>Observation balloon. The value of the <b>orient</b> property defines the type of balloon; 0 = spherical balloon, 1 = Caquot-style. The value of the <b>faction</b> property specifies the faction to which the balloon belongs.</dd> 
<dt><b>OX</b></dt> 
<dd>An Ox (type of cattle). The Ox does nothing except act as an obstacle, and does not need to be killed to advance to the next level. Does not appear in novice mode.</dd> 
<dt><b>BIRD</b></dt> 
<dd>A single bird that flies randomly around the level. The bird acts as an obstacle that the player(s) must avoid. Does not appear in novice mode.</dd> 
<dt><b>FLOCK</b></dt> 
<dd>A flock of birds moves along the top of the screen. The flock acts an obstacle and may disperse into many different birds if disturbed. Does not appear in novice mode.</dd>
</dl> <h2>FACTIONS</h2>
<p>Military objects belong to a &quot;faction&quot;; objects allied to a different faction are considered enemies. The color of the object indicates the faction:</p>
<dl> 
<dt><b>PLAYER1</b></dt> 
<dd>For planes, cyan fuselage and magenta wings. This corresponds to the human player in single player mode, and player 1 in multiplayer mode.</dd> 
<dt><b>PLAYER2</b></dt> 
<dd>For planes, magenta fuselage and cyan wings. This corresponds to the computer opponent in single player mode, and player 2 in multiplayer mode.</dd> 
<dt><b>NONE</b></dt> 
<dd>Used for animals / non-military targets.</dd>
</dl>
<p>The following values are also recognized; they are currently (effectively) unused, but may be used in the future if the multiplayer feature is extended to support more than two players.</p>
<dl> 
<dt><b>PLAYER3</b></dt> 
<dd>Maps to <b>PLAYER2</b> in single player mode, or <b>PLAYER1</b> in multiplayer mode. Planes of this faction are currently ignored in multiplayer mode.</dd> 
<dt><b>PLAYER4</b></dt> 
<dd>Maps to <b>PLAYER2</b>. Planes of this faction are currently ignored in multiplayer mode.</dd> 
<dt><b>PLAYER5</b>, <b>PLAYER7</b></dt> 
<dd>Maps to <b>PLAYER1</b>, but planes with this faction are currently ignored.</dd> 
<dt><b>PLAYER6</b>, <b>PLAYER8</b></dt> 
<dd>Maps to <b>PLAYER2</b>, but planes with this faction are currently ignored.</dd>
</dl> <h2>SYMBOLS SECTION</h2>
<p>The <b>symbols</b> section allows the game's graphics to be replaced. The section can contain a number of subsections, one for each type of graphic. Graphics are defined as multiline text strings. The following is an example of a <b>symbols</b> section that changes the hangar graphic to add an extra (white) flag:</p>

<pre>  symbols {
    swtrgsym {
      0:
      &quot;    -                 -         \n&quot; &amp;
      &quot;    - # # # #         - * * * * \n&quot; &amp;
      &quot;    - # # # #         - * * * * \n&quot; &amp;
      &quot;    -                 -         \n&quot; &amp;
      &quot;    -                 -         \n&quot; &amp;
      &quot;    -                 -         \n&quot; &amp;
      &quot;    -                 -         \n&quot; &amp;
      &quot;* * * * * * * * * * * * * * * * \n&quot; &amp;
      &quot;* * * * * * * * * * * * * * * * \n&quot; &amp;
      &quot;* * - - - - - - - - - - - - * * \n&quot; &amp;
      &quot;* * - * * * * * * * * * * - * * \n&quot; &amp;
      &quot;* * - * * * * * * * * * * - * * \n&quot; &amp;
      &quot;* * - * * * * * * * * * * - * * \n&quot; &amp;
      &quot;* * - * * * * * * * * * * - * * \n&quot; &amp;
      &quot;* * - * * * * * * * * * * - * * \n&quot; &amp;
      &quot;* * - * * * * * * * * * * - * * \n&quot;
    }
  }
</pre>
<p>Graphics are limited to the original four CGA colors: black (space); cyan (asterisk); magenta (hyphen) and white (number sign / pound / octothorpe). Cyan and magenta are swapped for enemy planes (single player) and player 2 (multiplayer).</p>
<p>The following graphics are defined:</p>
<dl> 
<dt><b>swplnsym</b> (16x16)</dt> 
<dd>Plane. There are four frames, for facing right (0), rotated 22.5 degrees counterclockwise (1), 45 degrees (2) and 67.5 degrees (3).</dd> 
<dt><b>swhitsym</b> (16x16)</dt> 
<dd>Crashing plane. There are two frames of animation.</dd> 
<dt><b>swwinsym</b> (16x16)</dt> 
<dd>Plane flying into the distance after completing the level. There are four frames of animation.</dd> 
<dt><b>swtrgsym</b> (16x16)</dt> 
<dd>Ground target. Each frame is a different target type and the values are those from <b>TARGET TYPES</b> below.</dd> 
<dt><b>swhtrsym</b> (16x16)</dt> 
<dd>Destroyed ground target. Each frame a different target type; the values are those from <b>TARGET TYPES</b> below. The number of pixels in the symbol control the size of the explosion when the target is destroyed.</dd> 
<dt><b>swballoonsym</b> (16x16)</dt> 
<dd>Observation balloon. Each type of balloon has three animation frames: drifting left, centered, and drifting right. Spherical balloon starts at frame 0 and Caquot-style balloon begins at frame 3.</dd> 
<dt><b>swoxsym</b> (16x16)</dt> 
<dd>Ox. There is one frame.</dd> 
<dt><b>swflksym</b> (16x16)</dt> 
<dd>Bird flock. There are two frames, for the &quot;flapping wings&quot; animation.</dd> 
<dt><b>swbrdsym</b> (4x2)</dt> 
<dd>Bird. There are two frames, for the &quot;flapping wings&quot; animation.</dd> 
<dt><b>swbmbsym</b> (8x8)</dt> 
<dd>Falling bomb. There are two frames, for facing right (0) and rotated 45 degrees counterclockwise (1).</dd> 
<dt><b>swmscsym</b> (8x8)</dt> 
<dd>Missile. There are four frames, for facing right (0), rotated 22.5 degrees counterclockwise (1), 45 degrees (2) and 67.5 degrees (3).</dd> 
<dt><b>swbstsym</b> (8x8)</dt> 
<dd>Starburst (flare). There are two frames of animation.</dd> 
<dt><b>swexpsym</b> (8x8)</dt> 
<dd>Debris after an explosion. There are eight frames for different types of debris.</dd> 
<dt><b>swmedalsym</b> (8x12)</dt> 
<dd>Medals. There are three frames for each different type.</dd> 
<dt><b>swribbonsym</b> (8x2)</dt> 
<dd>Ribbons. There are six frames for each different type.</dd> 
<dt><b>swshtsym</b> (16x16)</dt> 
<dd>Shot out window. There is a single frame.</dd> 
<dt><b>swsplsym</b> (32x32)</dt> 
<dd>Bird &quot;splatted&quot; into window. There is a single frame.</dd>
</dl> <h2>TARGET TYPES</h2>
<dl> 
<dt>0</dt> 
<dd>Hangar</dd> 
<dt>1</dt> 
<dd>Factory</dd> 
<dt>2</dt> 
<dd>Fuel tank</dd> 
<dt>3</dt> 
<dd>Tank</dd> 
<dt>4</dt> 
<dd>Truck</dd> 
<dt>5</dt> 
<dd>Tanker truck</dd> 
<dt>6</dt> 
<dd>Flag</dd> 
<dt>7</dt> 
<dd>Tent</dd> 
<dt>8-12</dt> 
<dd>User-defined target; the <b>symbols</b> section should be used to supply the graphics (see <b>SYMBOLS SECTION</b> above). Type 12 produces a big explosion like an oil tank when destroyed.</dd> 
<dt>13-17</dt> 
<dd>&quot;Passive&quot; user-defined target (does not fire at enemy planes). Type 17 produces a big explosion like an oil tank when destroyed.</dd> 
<dt>18</dt> 
<dd>Radio tower</dd> 
<dt>19</dt> 
<dd>Water tower</dd>
</dl> <h2>SOUNDS SECTION</h2>
<p>The <b>sounds</b> section allows the in-game music to be replaced. There is only one property at present, named <b>title_tune</b>; its value is a string containing a sequence of notes to play. The following is an example of a <b>sounds</b> section that replaces the title music with the beginning of &quot;Au Clair de la Lune&quot;:</p>

<pre>  sounds {
    title_tune:
    &quot;g4/r8/g4/r8/g4/r8/a4/r8/b2/r4/a2/r2/&quot; &amp;
    &quot;g4/r8/b4/r8/a4/r8/a4/r8/g2/r2/&quot;
  }
</pre>
<p>As seen, the format consists of a number of musical notes (a-g) separated by '/' characters. The notes are in the C major scale. Each note is followed by a number that indicates the length of the note as a fraction of a whole note; for example, 2 means half-note, 4 means quarter-note, etc. The following additional syntax is also supported:</p>
<ul> <li>For a rest, use &quot;r&quot; instead of a note character. The syntax is otherwise identical to that for a normal note, with the only difference being that no note will be played.</li> <li>To play a sharp, append a '+' character. For example, &quot;g+4/&quot; represents a quarter-length G#. Alternatively you can append a '-' to play a flat; for example &quot;e-2/&quot; is a half-length E-flat (aka D#).</li> <li>Prefix a note with &lt; or &gt; to shift down or up an octave. All subsequent notes will be played in this octave.</li> <li>Append a '.' character to play a dotted note. A dotted note plays for 50% longer than a normal note.</li>
</ul>
<p>The original DOS version of Sopwith interpreted notes as being in the A minor scale, but this is believed to have been a mistake and notes are now assumed to be in the more common C major scale. This does, however, mean that tunes from DOS .exe hacks will play differently; any A or B notes will need to be shifted down one octave to convert to the C major scale.</p> <h2>SEE ALSO</h2>
<p><b>sopwith</b>(6),</p> <h2>AUTHORS</h2>
<p>This manual page was written by Simon Howard.</p> <h2>HISTORY</h2>
<p>The original DOS version of Sopwith only supported a single level, although later versions increased the difficulty by repeatedly playing the same level again at increasing speeds. Some modifications were made by fans by hex-editing the DOS .exe file.</p>
<p>Some simple hacks just changed the name shown on the title screen (one changed it to &quot;Red Baron&quot;, for example). Some more elaborate mods that changed the level itself included &quot;Blokwit&quot; and &quot;Sokwith&quot;. Andrew Jenner even developed a basic level editor that allowed people to make their own maps, although the changes that can be made using this technique are inherently limited.</p>
<p>Full support for custom maps did not appear until 2024, with SDL Sopwith's v2.4 release. There will likely be further future extensions to this format to allow people to share more elaborate modifications to the game.</p>
