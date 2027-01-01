---
title: "tv_tmdb(1)"
name: "tv_tmdb"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_tmdb/"
description: "tv_tmdb – Augment XMLTV listings files with themoviedb.org data."
---

<p>tv_tmdb – Augment XMLTV listings files with themoviedb.org data.</p> <h2>SYNOPSIS</h2>
<pre><code>tv_tmdb
[--help] [--quiet]
[--configure] [--config-file FILE]
[--apikey KEY]
[--with-keywords] [--with-plot]
[--movies-only] [--actors NUMBER] [--reviews NUMBER]
[--stats] [--debug NUMBER]
[--output FILE] [FILE...]</code></pre><h2>PURPOSE</h2>
<p>tv_tmdb reads your xml file of tv programmes and attempts to find a matching entry for the programme title in The Movie Database community-built movie and TV database.</p>
<p>Access to the TMDB system uses their API interface to access data in realtime. Therefore you must be online to be able to augment your listings using tv_tmdb.</p>
<p>Using the TMDB system requires an API key which you can get from The Movie Database website (https://www.themoviedb.org/). The key is free for non-commercial use.</p>
<p>You will need to get this API key <b>before</b> you can start using tv_tmdb.</p> <h2>PARAMETERS</h2>
<p><b>--apikey KEY</b> your TMDB API key.</p>
<p><b>--output FILE</b> write to FILE rather than standard output.</p>
<p><b>--with-keywords</b> include tmdb keywords in the output file.</p>
<p><b>--with-plot</b> include tmdb plot summary in the output file.</p>
<p><b>--actors NUMBER</b> number of actors from tmdb to add (default=3).</p>
<p><b>--reviews NUMBER</b> number of reviews from tmdb to add (default=0).</p>
<p><b>--movies-only</b> only augment programs that look like movie listings (have a 4 digit 'date' field).</p>
<p><b>--quiet</b> disable all status messages (that normally appear on stderr).</p>
<p><b>--stats</b> output grab stats (stats output disabled in --quiet mode).</p>
<p><b>--configure</b> store frequent parameters in a config file (apikey, actors).</p>
<p><b>--config-file FILE</b> specify your own file location instead of XMLTV default.</p>
<p><b>--debug NUMBER</b> output info from movie matching (optional value to increase debug level: 2 is probably the max you will find useful).</p> <h2>DESCRIPTION</h2>
<p>All programs are checked against themoviedb.org (TMDB) data (unless --movies-only is used).</p>
<p>For the purposes of tv_tmdb, an &quot;exact&quot; match is defined as a case insensitive match against themoviedb.org data (which may or may not include the transformation of '&amp;' to 'and' and vice-versa).</p>
<p>If the program includes a 4 digit 'date' field the following matches are attempted, with the first successful match being used:</p>
<p>1. an &quot;exact&quot; title/year match against movie titles is done</p>
<p>2. an &quot;exact&quot; title match against tv series</p>
<p>3. an &quot;exact&quot; title match against movie titles with production dates within 2 years of the 'date' value.</p>
<p>Unless --movies-only is used, if the program does not include a 4 digit 'date' field the following matches are attempted, the first succeeding match is used:</p>
<p>1. an &quot;exact&quot; title match against tv series</p>
<p>When a match is found in the themoviedb.org data the following is applied:</p>
<p>1. the 'title' field is set to match exactly the title from the themoviedb.org data. This includes modification of the case to match and any transformations mentioned above.</p>
<p>2. if the match is a movie, the 'date' field is set to themoviedb.org 4 digit year of production.</p>
<p>3. the type of match found (Movie, or TV Series) is placed in the 'categories' field.</p>
<p>4. a url to the program on www.imdb.com is added.</p>
<p>5. the director is added if the match was a movie or if only one director is listed in the themoviedb.org data (because some tv series have. 30 directors).</p>
<p>6. the top 3 billing actors are added (use --actors [num] to adjust).</p>
<p>7. genres are added to 'categories' field.</p>
<p>8. TMDB user-ratings added to 'star-ratings' field.</p>
<p>9. TMDB keywords are added to 'keyword' fields (if --with-keywords used).</p>
<p>10. TMDB plot summary is added (if --with-plot used).</p>
<p>11. The top TMDB reviews are added (use --reviews [num] to adjust).</p> <h2>HOWTO</h2>
<p>1. In order to use tv_tmdb, you need an API key from themoviedb.org. These are free for Personal use. You need to create a log-in with themoviedb.org and then click on the API link on the Settings page. (See https://www.themoviedb.org/documentation/api )</p>
<p>2. run 'tv_tmdb --apikey &lt;key&gt; --output myxmlout.xml myxmlin.xml' or 'cat tv.xml | tv_tmdb --apikey &lt;key&gt; tv1.xml' or etc.</p>
<p>3. To use a config file to avoid entering your apikey on the commandline, run 'tv_tmdb --configure' and follow the prompts.</p>
<p>Feel free to report any problems with these steps at https://github.com/XMLTV/xmltv/issues.</p> <h2>BACKGROUND</h2>
<p>Like the original (pre Amazon) IMDb, &quot;The Movie Database&quot; (TMDB) (https://www.themoviedb.org/) is a community effort, and relies on people adding the movies.</p>
<p>Note TMDB is <i>not</i> IMDB...but it's getting there! As at December 2021, TMDB has over 700,000 movies and 123,000 TV shows while IMDB has approx 770,000 movies and 217,000 TV series. However there are bound to be some films/TV programmes on IMDb which are not on TMDB. So if you can't find a film that you can find manually on IMDb then you might consider signing up to TMDB and adding it yourself.</p> <h2>BUGS</h2>
<p>We only add movie information to programmes that have a 'date' element defined (since we need a year to work with when verifing we got the correct hit in the TMDB data).</p>
<p>A date is required for a movie to be augmented. (If no date is found in the incoming data then it is assumed the program is a tv series/episode.)</p>
<p>For movies we look for matches on title plus release-year within two years of the program date. We could check other data such as director or top 3 actors to help identify the correct match.</p>
<p>Headshots of the actors are possible with the TMDB data, but the XMLTV.dtd does not currently support them.</p> <h2>DISCLAIMER</h2>
<p>This product uses the TMDB API but is not endorsed or certified by TMDB.</p>
<p>It is <b>YOUR</b> responsibility to comply with TMDB's Terms of Use of their API.</p>
<p>In particular your attention is drawn to TMDB's restrictions on Commercial Use. Your use is deemed to be Commercial if <i>any</i> of:</p>
<p>1. Users are charged a fee for your product or a 3rd party's product or service or a 3rd party's service that includes some sort of integration using the TMDB APIs.</p>
<p>2. You sell services using TMDb's APIs to bring users' TMDB content into your service.</p>
<p>3. Your site is a &quot;destination&quot; site that uses TMDB content to drive traffic and generate revenue.</p>
<p>4. Your site generates revenue by charging users for access to content related to TMDB content such as movies, television shows and music.</p>
<p>If any of these events are true then you cannot use TMDB data in any part of your product or service without a commercial license.</p> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5)</p> <h2>AUTHOR</h2>
<p>Geoff Westcott, Jerry Veldhuis</p>
