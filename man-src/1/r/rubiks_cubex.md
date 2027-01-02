---
title: "rubiks_cubex(1)"
name: "rubiks_cubex"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rubiks_cubex/"
description: "rubiks_cubex – fast non-optimal solver for 3x3x3 Rubik's cube"
---

<p>rubiks_cubex – fast non-optimal solver for 3x3x3 Rubik's cube</p> <h2>SYNOPSIS</h2>
<p>rubiks_cubex</p><p>rubiks_cubex &lt;cube-layout&gt;[&lt;center-rotations&gt;]</p><p>rubiks_cubex random[-centers]</p><h2>DESCRIPTION</h2>
<dl> 
<dt>Solves a 3x3x3 Rubik's cube.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>(none)</b></dt> 
<dd>prints help screen with complete examples</dd> 
<dt><b>random</b></dt> 
<dd>randomly scrambles a cube then generate a solution</dd> 
<dt><b>random-centers</b></dt> 
<dd>randomly scrambles a cube then generate a solution, but will also fix center rotations</dd> 
<dt><b>&lt;cube-layout&gt;</b></dt> 
<dd>a 54-character string, representing each facelet on the cube, going from face to face in this order: top, left, front, right, back, bottom, with a number (1 through 6), in the order: left to right, top to bottom (as you're looking at each face)</dd> 
<dt><b>&lt;center-rotations&gt;</b></dt> 
<dd>an OPTIONAL 6-character addition to the string, representing the rotation of each center, with a number (0 through 3), in this order: top, left, front, right, back, bottom, in which the rotations are like so: 0, 1, 2, 3, which mean (respectively): center is rotated correctly, center is rotated 90 degrees clockwise, center is rotated 180 degrees, center is rotated 90 degrees counterclockwise.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>rubiks_cubex 212212212333333333626626626555555555141141141464464464</dt> 
 
<dt>cubex random</dt> 

</dl>
