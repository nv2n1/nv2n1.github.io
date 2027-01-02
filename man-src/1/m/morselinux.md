---
title: "morseLinux(1)"
name: "morselinux"
section: "1"
letter: "m"
url: "/docs/linux/man/1-morselinux/"
description: "morse, QSO, morseX11, morseLinux, morseOSS, morseALSA – Morse-code trainer and QSO generator for aspiring radio hams"
---

<p>morse, QSO, morseX11, morseLinux, morseOSS, morseALSA – Morse-code trainer and QSO generator for aspiring radio hams</p> <h2>SYNOPSIS</h2>
<pre><code>morse [-i] [-I] [-r] [-n num] [-R num] [-N num] [-C charset] [-w num] [-f num] [-v num] [-g num] [-f num] [-e] [-c] [-b] [-a] [-l] [-m] [-t] [-T] [-s] [-q] [-p num] [-E num] [-M num] [-d] [-A] [-B] [-S] [-x num] [-X num] [word...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>morse</b> program is a Morse-code trainer intended to help aspiring radio hams pass the 5-word-per-minute Element 1 test. It can take test text from a text file on standard input, or test words from its command-line arguments, or generate random text (-r) or play back what you type (-i).</p>
<p>A helper program, <b>QSO</b>, generates plausible QSOs that can be fed to the standard input of <b>morse</b>.</p>
<p>The following options control the behavior of <b>morse</b>:</p>
<p>-i</p>
<p>Play what you type.</p>
<p>-I</p>
<p>Like -i but don't turn off keyboard echoing.</p>
<p>-r</p>
<p>Generate random text. Starts out slanted towards easy letters, then slants towards ones you get wrong.</p>
<p>-n NUM</p>
<p>Make words (groups) NUM characters long. Valid values are between 1 and 20.</p>
<p>-R NUM</p>
<p>Set the total time (in minutes) to generate text.</p>
<p>-N NUM (default 0 means unlimited)</p>
<p>Set the total number of words (groups) to generate.</p>
<p>-C 'STRING' (default all available characters)</p>
<p>Select characters to send from this STRING only.</p>
<p>-w</p>
<p>words_per_minute</p>
<p>-f</p>
<p>frequency_in_hertz</p>
<p>-v</p>
<p>volume (zero to one, rather nonlinear)</p>
<p>-g</p>
<p>alternate_frequency (toggles via control-G in input FILE at a word break)</p>
<p>-F</p>
<p>Farnsworth_character_words_per_minute</p>
<p>-e</p>
<p>leave off the &lt;SK&gt; sound at the end</p>
<p>-c</p>
<p>complain about illegal characters instead of just ignoring them</p>
<p>-b</p>
<p>print each word before doing it</p>
<p>-a</p>
<p>print each word after doing it</p>
<p>-l</p>
<p>print each letter just before doing it</p>
<p>-m</p>
<p>print morse dots and dashes as they sound (this printing-intensive option slows the wpm down!)</p>
<p>-t</p>
<p>Type along with the morse, but don't see what you're typing (unless you make a mistake). You are allowed to get ahead as much as you want. If you get too far behind it will stop and resync with you. You can force it to resync at the next word end by hitting control-H. Hit ESC to see how you are doing, control-D to end. (The rightmost space in the printout marks where the average is. Farther left spaces separate off blocks of letters that are about twice as probable as the average to occur, three times, etc.)</p>
<p>-T</p>
<p>Like -t but see your characters (after they are played).</p>
<p>-s</p>
<p>Stop after each character and make sure you get it right. (implies -t)</p>
<p>-q</p>
<p>Quietly resyncs with your input (after you make a mistake).</p>
<p>-p NUM</p>
<p>Make you get it right NUM times, for penance. (implies -s).</p>
<p>-E NUM</p>
<p>If your count of wrong answers minus right answers for a given character exceeds this, the program will start prompting you. If above the maximum error prompt it will never prompt (implies -t).</p>
<p>-M NUM</p>
<p>If you get more than this number of characters behind, pause until you do your next letter. 1 behind is normal, 0 behind means never pause. This option mplies -t.</p>
<p>-d</p>
<p>Dynamically speed up or slow down depending on how you are doing. (if also-s, then -d <i>only speeds up</i>!)</p>
<p>-A</p>
<p>Add ISO 8859-1 (Latin-1) signs to test set.</p>
<p>-B</p>
<p>Add uncommon punctuation to test set.</p>
<p>-S</p>
<p>Add uncommon prosigns to test set.</p>
<p>-X</p>
<p>Set error volume. Error volume 0 means use console speaker.</p>
<p>-x</p>
<p>Set frequency of error tone.</p>
<p>Here is the basic International Morse codest that the program will train you in:</p>
 <pre>        A  .-          N  -.          1  .----       .  .-.-.-
        B  -...        O  ---         2  ..---       ,  --..--
        C  -.-.        P  .--.        3  ...--       ?  ..--..
        D  -..         Q  --.-        4  ....-       (  -.--.
        E  .           R  .-.         5  .....       -  -....-
        F  ..-.        S  ...         6  -....
        G  --.         T  -           7  --...
        H  ....        U  ..-         8  ---..
        I  ..          V  ...-        9  ----.
        J  .---        W  .--         0  -----
        K  -.-         X  -..-        /  -..-.
        L  .-..        Y  -.--        +  .-.-.
        M  --          Z  --..        =  -...-</pre> <p>The following characters are included if one uses the -B option:</p>
 <pre>        )  -.--.-      &quot;  .-..-.      _  ..--.-
        '  .----.      :  ---...      ;  -.-.-.
        $  ...-..-     !  -.-.--      @  .--.-.</pre> <p>The following procedural signals (prosigns) are also included if one uses -B:</p>
 <pre>&lt;AR&gt;    &quot;+&quot; over, end of message
&lt;AS&gt;    &quot;*&quot; please stand by (&lt;AS&gt; 5  Wait 5 Minutes) (&quot;.-...&quot;)
&lt;BT&gt;    &quot;=&quot; (double dash) pause, break for text
CL          going off the air (clear)
CQ          calling any station
K           go, invite any station to transmit
&lt;KN&gt;    &quot;(&quot; go only, invite a specific station to transmit
R           all received OK
&lt;SK&gt;    &quot;%&quot; end of contact (sent before call) (&quot;...-.-&quot;, known also as &lt;VA&gt;)</pre> <p>The following less-used prosigns are included if one uses the -S option:</p>
 <pre>&lt;AA&gt;    &quot;^&quot; new line (&quot;.-.-&quot;, the same as :a, ae)
&lt;BK&gt;    &quot;#&quot; invite receiving station to transmit (&quot;-...-.-&quot;)
&lt;KA&gt;    &quot;&amp;&quot; attention (&quot;-.-.-&quot;)
&lt;SN&gt;    &quot;~&quot; understood (&quot;...-.&quot;)</pre> <p>The following characters are included if one uses the -A option:</p>
 <pre>        :a  .-.-   (also for ae, the same as &lt;AA&gt;)
        `a  .--.-  (also oa, danish a with ring over it)
        ch  ----   (bar-ch ?, bar-h ?, ISO 8859-1 code 199 and 231 ?)
        -d  ..--.  (eth, overstrike d with -, ISO 8859-1 code 208 and 240)
        `e  ..-..
        ~n  --.--
        :o  ---.   (also for oe)
        :u  ..--   (also for ue)
        ]p  .--..  (thorn, overstrike ] with p, ISO 8859-1 code 222 and 254)
        paragraph  .-.-..  (ISO 8859-1 code 167 ?)</pre> <p>For the raw beginner trying to learn morse code, we recommend the following sequence:</p>

<p>1.Start learning the alphabet:</p> <pre>morse -r -s -T -d -w 5 -F 15 -p 5 -E -10</pre> 
<p>2.Then drill drill drill:</p> <pre>morse -r -s -T -d -w 5 -F 15 -p 5 -E 0</pre> 
<p>3.Real-time drill, with hints if you really need it:</p> <pre>morse -r -T -d -w 5 -F 15 -M 2 -E 4</pre> 
<p>4.Simulated test:</p> <pre>QSO | morse -e -T -d -w 5 -F 15</pre> 
<p>5.The dreaded random-letter test:</p> <pre>morse -r -T -d -w 5 -F 15</pre> 
<p>6.Finally try for greater and greater speed:</p> <pre>morse -r -T -d -w 13 -F 24</pre> <h2>AUTHORS</h2>
<p>Joe Dellinger &lt;joe@montebello.soest.hawaii.edu&gt;.</p>
<p>Updated 2005 by Eric S. Raymond &lt;esr@thyrsus.com&gt;.</p>
<p>Updated 2010 by Thomas Horsten &lt;thomas@horsten.com&gt;.</p>
<p>Other contributions by Jacek M. Holeczek and Marc Unangst.</p>
