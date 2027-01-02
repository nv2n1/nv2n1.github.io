---
title: "CDDB_get(3)"
name: "cddb_get"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cddb_get/"
description: "CDDB – Read the CDDB entry for an audio CD in your drive"
---

<p>CDDB – Read the CDDB entry for an audio CD in your drive</p> <h2>SYNOPSIS</h2>
<pre><code> use CDDB_get qw( get_cddb );
 my %config;
 # following variables just need to be declared if different from defaults
 $config{CDDB_HOST}="gnudb.gnudb.org";          # set cddb host
 $config{CDDB_PORT}=80;                 # set cddb port
 $config{CDDB_MODE}="http";                     # set cddb mode: cddb or http
 $config{CD_DEVICE}="/dev/cdrom";               # set cd device
 # user interaction welcome?
 $config{input}=1;   # 1: ask user if more than one possibility
                     # 0: no user interaction
 # get it on
 my %cd=get_cddb(\%config);
 unless(defined $cd{title}) {
   die "no cddb entry found";
 }
 # do something with the results
 print "artist: $cd{artist}\n";
 print "title: $cd{title}\n";
 print "category: $cd{cat}\n";
 print "cddbid: $cd{id}\n";
 print "trackno: $cd{tno}\n";
 my $n=1;
 foreach my $i ( @{$cd{track}} ) {
   print "track $n: $i\n";
   $n++;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module/script gets the CDDB info for an audio cd. You need LINUX, SUNOS or *BSD, a cdrom drive and an active internet connection in order to do that.</p> <h2>INSTALLATION</h2>
<p>Run &quot;perl Makefile.pl&quot; as usual. (&quot;make&quot;, &quot;make install&quot; next)</p> <h2>LICENSE &amp; DISCLAIMER</h2>
<p>This library is released under the same conditions as Perl, that is, either of the following:</p>
<p>a) the GNU General Public License Version 2 as published by the Free Software Foundation,</p>
<p>b) the Artistic License.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See either the GNU General Public License or the Artistic License for more details.</p>
<p>You should have received a copy of the Artistic License with this Kit, in the file named &quot;Artistic&quot;. If not, I'll be glad to provide one.</p>
<p>You should also have received a copy of the GNU General Public License along with this program, in the file names &quot;Copying&quot;; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307, USA.</p>
<p>If you use this library in a commercial enterprise, you are invited, but not required, to pay what you feel is a reasonable fee to the author, who can be contacted at armin@xos.net</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>(c) 2003 Armin Obersteiner &lt;armin(at)xos(dot)net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Linux: <i>/usr/include/linux/cdrom.h</i>, Solaris, *BSD: <i>/usr/include/sys/cdio.h</i>.</p>
