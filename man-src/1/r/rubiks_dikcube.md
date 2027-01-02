---
title: "rubiks_dikcube(1)"
name: "rubiks_dikcube"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rubiks_dikcube/"
description: "rubiks_dikcube – solver for 3x3x3 Rubik's cube using Kociemba's algorithm"
---

<p>rubiks_dikcube – solver for 3x3x3 Rubik's cube using Kociemba's algorithm</p> <h2>SYNOPSIS</h2>
<p>rubiks_dikcube -t</p><p>rubiks_dikcube -p</p><h2>DESCRIPTION</h2>
<dl> 
<dt>Solves a 3x3x3 Rubik's cube using Kociemba's algorithm</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd>a configuration will be entered from standard input</dd> 
<dt><b>-p</b></dt> 
<dd>a pattern will be entered from standard input</dd>
</dl> <h2>CONFIGURATION FORMAT</h2>
<p>The input should give the successive faces as follows: <br/> B <br/> L U R D <br/> F</p>
<p>although different letters can be used. So first the first 9 faces of B, followed by 3 faces of L, U, R and D all three times, followed by the faces of F. The program will give the translation between the symbols actually used and the symbols used in the solution. So you might give the faces in the order <br/> T <br/> L F R B <br/> D</p>
<p>but the program will use the translation T -&gt; B -&gt; D -&gt; F -&gt; U! Error messages about wrong position are *after* translation!</p> <h2>PATTERN FORMAT</h2>
<p>A pattern can be entered in the following format, where a solved cube is represented by <br/> BBB <br/> BBB <br/> BBB <br/> LLLUUURRRDDD <br/> LLLUUURRRDDD <br/> LLLUUURRRDDD <br/> FFF <br/> FFF <br/> FFF*</p>
<p>Whitespace and newlines can be omitted and the * is required to start the program.</p>
