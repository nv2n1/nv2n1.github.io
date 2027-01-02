---
title: "movie-title(1)"
name: "movie-title"
section: "1"
letter: "m"
url: "/docs/linux/man/1-movie-title/"
description: "movie-title – Creates a menu for a set of movies on a DVD"
---

<p><b>movie-title</b> - Creates a menu for a set of movies on a DVD</p> <h2>SYNOPSIS</h2>
<pre><code>movie-title [-C] -o output -t title_seq [-T XxY] [-s start] [-c interval] source_video [...]</code></pre><h2>DESCRIPTION</h2>
<p>This program takes one or more video streams (which are the <b>.m2v</b> or <b>.vob</b> files that are produced by <b>movie-to-dvd</b>) and exactly one title sequence (as produced by <b>movie-make-title</b> or <b>movie-make-title-simple</b>) and combines all of them into a navigational menu from which a viewer of the DVD can choose which movie he or she wants to see.</p>
<p>The program will produce a VOB file that can be used as a menu if you want to do your own DVD authoring, but it will also produce an XML file that can be used directly as an input file for <b>dvdauthor</b>, the program that you will most likely be using to create the DVD images that you can burn on a real DVD.</p> <h2>THE MENU</h2>
<p>The menu will look as follows: the background that will fill the entire screen will be the supplied title sequence (as produced by <b>movie-make-title</b> or <b>movie-make-title-simple</b>). The sound from the title sequence (if any) will be audible while the viewer is choosing which movie to watch.</p>
<p>If the <b>animated</b> type of menu was chosen in <b>movie-make-title</b> or <b>movie-make-title-simple</b>, each movie in the menu will be presented by having a rectangle in the menu in which a picture-in-picture version of that movie is display (exactly as long as the title sequence is itself).</p>
<p>If the <b>static</b> type of menu was chosen in <b>movie-make-title</b> or <b>movie-make-title-simple</b>, each movie in the menu will be presented by having a rectangle in the menu in which one frame of that movie is displayed, that will remain unchanged while the menu is being displayed.</p>
<p>If the <b>none</b> type of menu was chosen in <b>movie-make-title</b> or <b>movie-make-title-simple</b>, none of the movies in the menu will have a preview image at all.</p>
<p>Below the rectangle (or below the navigation button(s) if there is no preview image), the name of the movie will be displayed. If no further information is supplied (see further on), the movie's file name will be used as the title (which is most likely not what you want), otherwise the supplied title will be used. Above the rectangle (or above the title if no preview images are present), a &quot;play&quot; icon will be displayed, which can be chosen by using the DVD player's remote to play the movie. If more information is supplied (more than just a title), an extra &quot;information&quot; icon will be displayed as well, which can be selected in order to view the extra supplied information.</p> <h2>EXTRA INFORMATION</h2>
<p>If supplied, one can also add information about the movies to the DVD: an extra information icon will appear with the movie's title, and when chosen, the information will appear for the viewer to read. If there is more information than will fit onto the screen, a scrollbar will be created, and the viewer will be able to scroll by using the up and down keys on his or her DVD player's remote control.</p>
<p>The way the extra information works is as follows: create a file with the same name as the video stream's name, except using <b>.info</b> as the extension instead of <b>.m2v</b> or <b>.vob</b>. So if you have a video stream called <b>my_home_video.m2v</b>, then you should create a text file called <b>my_home_video.info</b>.</p> <h2>EXTRA INFORMATION FORMAT</h2>
<p>The file has a certain format: the first line should be the title of the movie as it should be displayed in the menu. You may use the special character <b>^</b> (carrot, usually shift-6) to split up the title into multiple lines. This is useful when the title is quite long and is too wide to fit in the grid.</p>
<p>The remainder of the file may be used to supply information about the movie. If the file contains only one line, only the title will be used and no &quot;information&quot; icon will be displayed for this movie. Lines should normally not be any wider than about 60 characters to avoid the lines being wider than the screen can display.</p> <h2>EXTRA INFORMATION COLORS</h2>
<p>To introduce some extra clarity, you may specify in which color a line should be displayed. Usually, the text is white (and the background is always black). You may type a hash mark (<b>#</b>) followed by a six-character hexadecimal color code (the same as those used on the web) followed by a space followed by the line itself to display a line in a certain color.</p> <h2>EXTRA INFORMATION EXAMPLE</h2>
<p>An example of a <b>.info</b> file could be:</p>
<p>My first words <br/> #ffff00 Title: <br/> My first words</p>
<p>#ff00ff Date: <br/> September 8th, 1975</p>
<p>#ff0000 Synopsis: <br/> A home video that captures my first words as a child!</p>
<p>In this case, the title is &quot;My first words&quot;, which will be displayed in the DVD menu. Further more, extra information is supplied, which can be viewed using the &quot;information&quot; icon on the DVD. The &quot;Title:&quot; line will be in yellow, the &quot;Date:&quot; line in magenta and the &quot;Synopsis:&quot; line will be presented in red. The other text will be in plain white.</p> <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><b>-o output</b></dt> 
<dd>Specifies the name of the menu VOB file that should be produced by this program.</dd>
<dd>Not only this file is created, but a whole lot of other files as well. These files can be automatically cleaned up by using the <b>-C</b> option (see the information there).</dd> 
 
<dd>The most notable files are <b>output</b> itself (which is a VOB file that can be used as a menu, if you want to do your own DVD authoring) and <b>output</b>-dvdauthor.xml, which is an XML file that can be given to <b>dvdauthor</b>'s <b>-x</b> option to create the DVD image for you.</dd> 
 
<dd>There is also <b>output</b>-overlay.gif, which will contain the titles and the rectangles used in the menu. This file can be viewed to see whether the titles all fit nicely in the menu before you decide to burn it to a real DVD.</dd> 
 
<dd>Personally, I usually use the name <b>title.vob</b> (short and to-the-point).</dd></dl>
<dl> 
<dt><b>-C</b></dt> 
<dd>When this option is supplied (and the rest the of arguments remain as they were when the program is first run), the program will clean up all the temporary files that were created for producing the DVD image. When the program is run without this option, it will suggest a command line to run including this option when it finishes, to clean up.</dd> 
<dt><b>-t title_sequence</b></dt> 
<dd>This option tells the program which title sequence directory to use, which must have been created my <b>movie-make-title</b> or <b>movie-make-title-simple</b> beforehand. Please look in the manual pages for <b>movie-make-title</b> and <b>movie-make-title-simple</b> for more information on how to use those programs.</dd> 
<dt><b>-T XxY</b></dt> 
<dd>Normally, the program will determine by itself what the optimal grid size is in which to present all the movies at once. For example, if there are five movies, it will set the grid size to three by two (leaving one space blank). Using this option, you may override the program's default grid size and set it to X by Y (note the letter <b>x</b> in between the two numbers). If you specify a grid size that has more spaces than there are movies, the last few spaces will be left blank. If you specify a grid size that has fewer spaces than there are movies, the program will tell you so and will refuse to run.</dd> 
<dt><b>-s start</b></dt> 
<dd>Normally, the program will start capturing frames for the picture-in-picture versions of the movies to put in the menu from the beginning (first frame) of those movies. This is often just fine, but sometimes you will want to start capturing frames somewhere beyond the start. You could want this if all the movies start the same way, for example. You'll also want to use this if you are displaying static preview images in your menu: if you don't, you will probably just see a black image because the first image of a movie is rarely anything useful. Using this option, you can specify a number seconds, which will be used as a seek position in the movie before any frames are captured.</dd> 
<dt><b>-c interval</b></dt> 
<dd>Sets how long a chapter lasts in the movies. Chapters are created every <b>interval</b> minutes in the movies. This makes the movie easy to navigate with a DVD player's remote control. The default is 2 minutes. If you do not want chapters to be created, specify <b>none</b>.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>If this program is called with a incorrect set of parameters, it will print a diagnostic message telling the user what went wrong. Also, it will then print its usage information, listing all the options and their meanings.</p>
<p>The program tells you what it is doing while it is running.</p> <h2>EXAMPLE</h2>
<dl> 
<dt>The command line that I use most often is:</dt> 

<dd><b>movie-title</b> -o title.vob -t title <i>input1.m2v</i> <i>input2.m2v</i></dd></dl> <h2>AFTER RUNNING THE PROGRAM</h2>
<p>Once the program has been run, you should run <b>dvdauthor</b> to create a DVD image that you can burn to a real DVD. The program will tell you how to run <b>dvdauthor</b> once it has finished. Also, it will suggest what to run after <b>dvdauthor</b> has done its job to clean up all the temporary files that are no longer necessary at that point.</p> <h2>BURNING THE IMAGE TO A REAL DVD</h2>
<p>Once you have created a DVD image with <b>dvdauthor</b>, you may burn it onto a real DVD. How this is done depends on which program you use for that. Personally, I use <b>growisofs</b>. The command line that I use for that program is:</p>
<dl> 
 
<dd><b>growisofs</b> -dvd-video -Z /dev/dvd <i>directory_with_image</i></dd>
</dl>
<p>The <i>directory_with_image</i> is the directory that you specified in <b>dvdauthor</b>'s <b>-o</b> option.</p> <h2>MOVIES WITH MORE THAN ONE PART</h2>
<p>Some movies are split up into more than one part. That is, you have more than one <b>.m2v</b> or <b>.vob</b> file, which together make up the entire movie. For example, you could have a movie that has been split up into separate sections, each lasting a half hour at the most.</p>
<p>In this case, you don't want all the sections to appear in the menu, just the section from which you want to rip the picture-in-picture view for use in the menu.</p>
<p>You should supply just the <b>.m2v</b> or <b>.vob</b> as an argument to this program from which you want to rip the frames for use in the menu, along with any other <b>.m2v</b> or <b>.vob</b> files that you want to appear in the menu. Once the program is done, just before you run <b>dvdauthor</b>, you should edit the file called <b>output</b>-dvdauthor.xml. Look for the line that contains the file name of the section of the movie that you specified on the command line. Copy this line and paste it below the existing line until you have as many lines as that there are parts of the movie. Now, edit the file names in each of the lines so that you end up naming all of the sections of the movie.</p>
<p>Now, when you run <b>dvdauthor</b>, it will join all of the sections together into one complete movie. It will do this for all the movies that had been split up.</p> <h2>SEE ALSO</h2>
<p><b>videotrans</b>(1), <b>movie-make-title</b>(1), <b>movie-make-title-simple</b>(1), <b>movie-to-dvd</b>(1), <b>movie-compare-dvd</b>(1), <b>movie-rip-epg.data</b>(1)</p> <h2>AUTHOR</h2>
<p>The author is Sven Berkvens-Matthijsse (sven@berkvens.net). Please send any project related e-mail to <b>videotrans@berkvens.net</b>.</p> <h2>BUGS</h2>
<p>None known. Please report any bugs to <b>videotrans@berkvens.net</b>!</p>
