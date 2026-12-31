---

title: "tv_imdb(1)"
name: "tv_imdb"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_imdb/"
description: "tv_imdb – Augment XMLTV listings files with imdb.com data."
---

<p>tv_imdb – Augment XMLTV listings files with imdb.com data.</p> <h2>SYNOPSIS</h2>
<p>tv_imdb --imdbdir &lt;dir&gt; [--help] [--quiet] [--download] [--movies-only] [--filesort] [--nosystemsort] [--prepStage (1-9,all)]</p><p>tv_imdb --imdbdir &lt;dir&gt; [--help] [--quiet] [--with-keywords] [--with-plot] [--movies-only] [--actors NUMBER] [--stats] [--debug] [--output FILE] [FILE...]</p><p>tv_imdb --imdbdir &lt;dir&gt; --validate-title 'movie title' --validate-year 2004 [--with-keywords] [--with-plot] [--debug]</p><h2>DESCRIPTION</h2>
<p>tv_imdb is very similar to tv_cat in semantics (see tv_cat), except whenever a programme appears with &quot;date&quot; entry the title and date are used to look up extra data using XMLTV::IMDB.</p>
<p><b>--output FILE</b> write to FILE rather than standard output.</p>
<p><b>--with-keywords</b> include IMDb keywords in the output file.</p>
<p><b>--with-plot</b> include IMDb plot summary in the output file.</p>
<p><b>--actors NUMBER</b> number of actors from IMDb to add (default=3).</p>
<p><b>--quiet</b> disable all status messages (that normally appear on stderr).</p>
<p><b>--download</b> try to download data files if they are missing (in --prepStage).</p>
<p><b>--stats</b> output grab stats (stats output disabled in --quiet mode).</p>
<p><b>--debug</b> output info from movie matching</p>
<p><b>--movies-only</b> only augment programs that look like movie listings (4 digit 'date' field).</p>
<p>All programs are checked against imdb.com data (unless --movies-only is used).</p>
<p>For the purposes of tv_imdb, an &quot;exact&quot; match is defined as a case insensitive match against imdb.com data (which may or may not include the transformation of '&amp;' to 'and' and vice-versa.</p>
<p>If the program includes a 4 digit 'date' field the following matches are attempted, with the first successful match being used:</p>
<p><b>1.</b> an &quot;exact&quot; title/year match against movie titles is done</p>
<p><b>2.</b> an &quot;exact&quot; title match against tv series (and tv mini series)</p>
<p><b>3.</b> an &quot;exact&quot; title match against movie titles with production dates within 2 years of the 'date' value.</p>
<p>Unless --movies-only is used, if the program does not include a 4 digit 'date' field the following matches are attempted, the first succeeding match is used:</p>
<p><b>1.</b> an &quot;exact&quot; title match against tv series (and tv mini series)</p>
<p>When a match is found in the imdb.com data the following is applied:</p>
<p><b>1.</b> the 'title' field is set to match exactly the title from the imdb.com data. This includes modification of the case to match and any transformations mentioned above.</p>
<p><b>2.</b> if the match is a movie, the 'date' field is set to imdb.com 4 digit year of production.</p>
<p><b>3.</b> the type of match found (Movie, TV Movie, Video Movie, TV Series, or TV Mini Series) is placed in the 'categories' field.</p>
<p><b>4.</b> the url to the www.imdb.com page is added</p>
<p><b>5.</b> the director is added if the match was a movie or if only one director is listed in the imdb.com data (because some tv series have &gt; 30 directors)</p>
<p><b>6.</b> the top 3 billing actors are added (use -actors [num] to adjust).</p>
<p><b>7.</b> genres added to 'categories' field (current list of genres are Short, Drama, Comedy, Documentary, Animation, Adult, Action, Family, Romance, Crime, Thriller, Musical, Adventure, Western, Horror, Sci-Fi, Fantasy, Mystery, War, Film-Noir, Music</p>
<p><b>8.</b> imdb user ratings added to 'star-ratings' field.</p>
<p><b>9.</b> imdb keywords added to 'keyword' fields (if --with-keywords used).</p>
<p><b>10.</b> imdb plot summary is added (if --with-plot used).</p> <h2>HOWTO In order to use tv_imdb, you need:</h2>
<p><b>1.</b> choose a directory location to use for the tv_imdb database (you'll need about 1 GB of free space),</p>
<p><b>2a.</b> run 'tv_imdb --imdbdir &lt;dir&gt; --prepStage all --download' to download the list files from imdb.com. Or,</p>
<p><b>2b</b> If you have a slow network connection you may prefer to omit the '--download' flag and be prompted for what you need to download by hand. See &lt;http://www.imdb.com/interfaces&gt; for the download sites. Then once you have the files rerun without '--download'.</p>
<p>Note: '--prepStage' requires up to 520MB of memory. This can be reduced a little by running each prepStage separately, using --prepStage with each of the stages individually (see --help for details). Memory use can be reduced further by using --filesort option when building the database. This will try to use the operating system to sort the interim data files rather than sorting in memory. If this system sort does not work for you then you can use the File::Sort package if it is installed on your system, by also adding the option --nosystemsort (however this method of sorting is very slow). If you specify neither option then Perl will sort the files in memory.</p>
<p>If you are only interested in movies, you can reduce the memory required and the size of the database by passing the --movies-only option to the database build, which will exclude tv-series from the database.</p>
<p><b>3.</b> Once you have the database loaded try 'cat tv.xml | tv_imdb --imdbdir &lt;dir&gt; &gt; tv1.xml'.</p>
<p>Feel free to report any problems with these steps at https://github.com/XMLTV/xmltv/issues.</p> <h2>TESTING</h2>
<p>The --validate-title and --validate-year flags can be used to validate the information in the tv_imdb database. For exmple:</p>

<pre>   tv_imdb --imdbdir . --validate-title 'Army of Darkness' --validate-year 1994
</pre> <h2>BUGS</h2>
<p>Could use a --configure step just like the grabbers so you do not have to specify the --imdbdir on the command line every time. Also this could step you through the prep stages with more description of what is being done and what is required. Configure could also control the number of actors to add (since some movies have an awful lot), currently we are adding the top 3.</p>
<p>How and what to look up needs to be option driven.</p>
<p>Needs some more controls for fine tuning &quot;close&quot; matches. For instance, currently it looks like the North America grabber only has date entries for movies, but the imdb.com data contains made for video movies as well as as real movies, so it's possible to get the wrong data to be inserted. In this case we may want to say &quot;ignore tv series&quot; and &quot;ignore tv mini series&quot;. Along with this, we'd want to define what a &quot;close&quot; match is. For instance does a movie by the same title with a date out by 1 year or 2 years considered a match (currently we're using 2).</p>
<p>Nice to haves include: verification/addition of programme MPAA/VCHIP ratings, addition of imdb.com user ratings (by votes) to programmes. Potentially we could expand to include &quot;country of origin&quot;, &quot;description&quot;, &quot;writer&quot; and &quot;producer&quot; credits, maybe even &quot;commentator&quot;.</p>
<p>Heh, if the XMLTV.dtd supported it, we could even include urls to head shots of the actors :)</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5)</p> <h2>AUTHOR</h2>
<p>Jerry Veldhuis, jerry@matilda.com</p>
