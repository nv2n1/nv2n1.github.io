---
title: "plakativ-gui(1)"
name: "plakativ-gui"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plakativ-gui/"
description: "plakativ – create posters and banners"
---

<p>plakativ – create posters and banners</p> <h2>DESCRIPTION</h2>
<p>usage: plakativ [-h] [-v] [-V] [--gui | <b>--nogui]</b> [--size LxL |</p>
<dl> 
 
<dd><b>--factor</b> MULT | <b>--maxpages</b> NUM] [-o OUTPUT] [--pagenum PAGENUM] [--pagesize LxL] [--border L[:L[:L[:L]]]] [--layouter {simple,complex}] [--remove-alpha] [--cover-page] [--cutting-guides] [--page-numbers] [--poster-border] [input]</dd>
</dl>
<p>Create large posters by printing and gluing together smaller pages.</p>
<p>This program is for situations when you want to create a large poster or banner but do not have a printer that supports large sheets of paper. Plakativ allows one to enlarge and split a PDF across multiple pages, creating another PDF with pages of the desired printable size. After printing, the pages can be cut and glued together to form a larger poster. Features:</p>
<dl> 
 
<dd>- lossless operation - no pixel artifacts when upscaling if PDF contains vector graphics - GUI with preview functionality - complex layouter to save paper - optimize by number of pages, output poster size or multiple of input area - support for raster images as input if img2pdf is available</dd>
</dl> <h2>OPTIONS</h2> <h3>positional arguments:</h3>
<dl> 
<dt>input</dt> 
<dd>input filename (default: stdin)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Makes the program operate in verbose mode, printing messages on standard error.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Prints version information and exits.</dd> 
<dt><b>--gui</b></dt> 
<dd>run tkinter gui (default on Windows)</dd> 
<dt><b>--nogui</b></dt> 
<dd>don't run tkinter gui (default elsewhere)</dd> 
<dt><b>--size</b> LxL</dt> 
<dd>Poster width/height either as width times height or one of the known paper sizes (see below). Cannot be used together with <b>--factor</b> or <b>--maxpages</b>.</dd> 
<dt><b>--factor</b> MULT</dt> 
<dd>Poster size as multiple of input page area. Cannot be used together with <b>--size</b> or <b>--maxpages</b>.</dd> 
<dt><b>--maxpages</b> NUM</dt> 
<dd>Maximum possible poster size with the given number of pages. Cannot be used together with <b>--size</b> or <b>--factor</b>.</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT</dt> 
<dd>output filename (default: stdout)</dd> 
<dt><b>--pagenum</b> PAGENUM</dt> 
<dd>Page number of input PDF to turn into a poster (default: 1)</dd> 
<dt><b>--pagesize</b> LxL</dt> 
<dd>Width and height of the output pages or one of the known paper sizes (see below). This is the paper size that you are printing on with your printer (default: A4)</dd> 
<dt><b>--border</b> L[:L[:L[:L]]]</dt> 
<dd>The borders on each output page for gluing. This specifies how much the pages overlap each other. If your printer cannot print borderless, then this value should also be larger than the border up to which your printer is able to print. The default unit is mm. Other possible units are cm, in and pt. One value sets the border on all four sides. Multiple values are separated by a colon. With two values, the first value sets top and bottom border and the second value sets left and right border. With three values, the first value sets the top border, the second value the left and right border and the third value the bottom border. Four values set top, right, bottom and left borders in that order.</dd> 
<dt><b>--layouter</b> {simple,complex}</dt> 
<dd>The algorithm arranging the individual pages making the poster. The simple layout has all pages in the same orientation. The complex layout is able to sometimes require less pages for the same poster size and is allowed to rotate pages.</dd> 
<dt><b>--remove-alpha</b></dt> 
<dd>When the input is a raster image instead of a PDF document, plakativ can remove the alpha channel for you. The resulting PDF poster might not be lossless anymore.</dd> 
<dt><b>--cover-page</b></dt> 
<dd>Add a cover page as the first page which shows the resulting layout. This is especially interesting for the complex layouter unless you like puzzles.</dd> 
<dt><b>--cutting-guides</b></dt> 
<dd>Print light-gray dashed lines that surround the visible part of each page and can help with easier cutting and gluing of the pages. This is generally only needed if the poster does not contain enough detail for accurate gluing.</dd> 
<dt><b>--page-numbers</b></dt> 
<dd>Print a small number of each page to uniquely identify each sheet. This is especially useful in combination with <b>--cover-page</b> because the numbers on the cover page correspond to the page numbers.</dd> 
<dt><b>--poster-border</b></dt> 
<dd>If the poster itself has a white background and it is important that the final result has precisely the desired poster size, then this option will print a light-gray dashed border around the whole poster, so that it can be accurately cut to the correct overall size.</dd>
</dl> <h3>Poster size:</h3>
<dl> 
 
<dd>There are three ways to set the size of the final poster. The desired method is selected using the mutually exclusive options <b>--size</b>, <b>--factor</b> and <b>--maxpages</b>. The <b>--size</b> option allows one to specify a width and height into which the input will be fitted, swapping width and height as necessary, to create the largest possible poster with those dimensions while keeping the aspect ratio of the input. The <b>--factor</b> option scales the area of the input by the given multiplier. If the input is a DIN A4 page, then a factor of 2 will create a DIN A3 poster. The <b>--maxpages</b> option allows one to specify a maximum number of pages one is willing to print out and creates the largest possible poster that can possibly be created with the given number of pages. For example, printing a DIN A1 poster on DIN A4 pages with a border of 15 mm will require 15 pages with the simple layouter engine. With <b>--maxpages</b>=<i>15</i> a slightly larger poster will be generated but will make better use of the available number of pages of paper. Using the complex layouter, an even bigger poster can be generated with just 15 pages of paper by changing the orientation of some of them.</dd>
</dl> <h3>Paper sizes:</h3>
<dl> 
 
<dd>You can specify the short hand paper size names shown in the first column in the table below as arguments to the <b>--pagesize</b> and <b>--imgsize</b> options. The width and height they are mapping to is shown in the second column. Giving the value in the second column has the same effect as giving the short hand in the first column. The values are case insensitive.</dd>
</dl>
<dl> 
<dt>A0</dt> 
<dd>841mmx1189mm</dd> 
<dt>A1</dt> 
<dd>594mmx841mm</dd> 
<dt>A2</dt> 
<dd>420mmx594mm</dd> 
<dt>A3</dt> 
<dd>297mmx420mm</dd> 
<dt>A4</dt> 
<dd>210mmx297mm</dd> 
<dt>A5</dt> 
<dd>148mmx210mm</dd> 
<dt>A6</dt> 
<dd>105mmx148mm</dd> 
<dt>Legal</dt> 
<dd>8.5inx14in</dd> 
<dt>Letter</dt> 
<dd>8.5inx11in</dd> 
<dt>Tabloid</dt> 
<dd>11inx17in</dd>
</dl> <h3>Borders, cutting and gluing:</h3>
<dl> 
 
<dd>The border on each page set using the <b>--border</b> option has two purposes. Firstly, the border is useful for printers that do not support borderless printing. Secondly, the border is the area where the individual pages overlap and can be glued together. Before gluing, cut away the border area where the printer was unable to print on. As long as you stay within the distance set by the <b>--border</b> option, you don't need precision tools to do the cutting but can cut freehand using a pair of scissors. You only need to cut the borders from those edges that will end up being glued onto another piece of paper. By keeping even the area at the border your printer could not print on from the paper at the bottom you maintain a larger area for the glue.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To run the tkinter GUI execute either:</p>
<dl> 
 
<dd>$ plakativ-gui <br/> $ plakativ --gui</dd>
</dl>
<p>To use plakativ without GUI from the command line you can run:</p>
<dl> 
 
<dd>$ plakativ --size A1 --output=poster.pdf input.pdf</dd>
</dl>
<p>This will create a file poster.pdf with multiple DIN A4 pages which, after being cut and glued together will form a DIN A1 poster of the content on the first page of input.pdf.</p>
<p>If img2pdf is available as a Python module, then plakativ can also use raster images as input. Since img2pdf refuses to work on images with an alpha channel, you can instruct plakativ to remove the alpha channel for you with the --remove-alpha flag:</p>
<dl> 
 
<dd>$ plakativ --size A1 --output=poster.pdf --remove-alpha input.png</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Johannes Schauer Marin Rodrigues &lt;josch@mister-muffin.de&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://gitlab.mister-muffin.de/josch/plakativ/issues</p>
