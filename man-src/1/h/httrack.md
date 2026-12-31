---

title: "httrack(1)"
name: "httrack"
section: "1"
letter: "h"
url: "/docs/linux/man/1-httrack/"
description: "httrack – offline browser : copy websites to a local directory"
---

<p>httrack – offline browser : copy websites to a local directory</p> <h2>SYNOPSIS</h2>
<pre><code>httrack [ url ]... [ -filter ]... [ +filter ]... [ -O, --path ] [ -w, --mirror ] [ -W, --mirror-wizard ] [ -g, --get-files ] [ -i, --continue ] [ -Y, --mirrorlinks ] [ -P, --proxy ] [ -%f, --httpproxy-ftp[=0] ] [ -%b, --bind ] [ -rN, --depth[=N] ] [ -%eN, --ext-depth[=N] ] [ -mN, --max-files[=N] ] [ -MN, --max-size[=N] ] [ -EN, --max-time[=N] ] [ -AN, --max-rate[=N] ] [ -%cN, --connection-per-second[=N] ] [ -%G, --pause ] [ -GN, --max-pause[=N] ] [ -cN, --sockets[=N] ] [ -TN, --timeout[=N] ] [ -RN, --retries[=N] ] [ -JN, --min-rate[=N] ] [ -HN, --host-control[=N] ] [ -%P, --extended-parsing[=0] ] [ -n, --near ] [ -t, --test ] [ -%L, --list ] [ -%S, --urllist ] [ -%m, --sitemap ] [ -NN, --structure[=N] ] [ -%N, --delayed-type-check[=N] ] [ -%D, --cached-delayed-type-check[=0] ] [ -%M, --mime-html[=0] ] [ -%Z, --single-file[=0] ] [ -LN, --long-names[=N] ] [ -KN, --keep-links[=N] ] [ -x, --replace-external ] [ -%x, --disable-passwords[=0] ] [ -%q, --include-query-string[=0] ] [ -%g, --strip-query ] [ -%C, --host-alias ] [ -o, --generate-errors[=N] ] [ -X, --purge-old[=0] ] [ -%p, --preserve ] [ -%T, --utf8-conversion[=0] ] [ -bN, --cookies[=N] ] [ -%K, --cookies-file ] [ -%Y, --why ] [ -u, --check-type[=N] ] [ -j, --parse-java[=N] ] [ -sN, --robots[=N] ] [ -%h, --http-10[=0] ] [ -%k, --keep-alive[=0] ] [ -%z, --disable-compression[=0] ] [ -%B, --tolerant[=0] ] [ -%s, --updatehack[=0] ] [ -%u, --urlhack[=0] ] [ -%A, --assume ] [ -@iN, --protocol[=N] ] [ -%w, --disable-module ] [ -F, --user-agent ] [ -%R, --referer ] [ -%E, --from ] [ -%F, --footer ] [ -%l, --language ] [ -%a, --accept ] [ -%X, --headers ] [ -C, --cache[=N] ] [ -k, --store-all-in-cache ] [ -%r, --warc ] [ -%d, --changes[=0] ] [ -%n, --do-not-recatch[=0] ] [ -%v, --display[=N] ] [ -Q, --do-not-log ] [ -q, --quiet ] [ -z, --extra-log ] [ -Z, --debug-log ] [ -v, --verbose ] [ -f, --file-log ] [ -f2, --single-log ] [ -I, --index[=0] ] [ -%i, --build-top-index[=0] ] [ -%I, --search-index[=N] ] [ -pN, --priority[=N] ] [ -S, --stay-on-same-dir ] [ -D, --can-go-down ] [ -U, --can-go-up ] [ -B, --can-go-up-and-down ] [ -a, --stay-on-same-address ] [ -d, --stay-on-same-domain ] [ -l, --stay-on-same-tld ] [ -e, --go-everywhere ] [ -%H, --debug-headers ] [ -%!, --disable-security-limits[=0] ] [ -V, --userdef-cmd ] [ -%W, --callback ] [ -y, --background-on-suspend[=0] ] [ -K, --keep-links[=N] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>httrack</b> allows you to download a World Wide Web site from the Internet to a local directory, building recursively all directories, getting HTML, images, and other files from the server to your computer. HTTrack arranges the original site's relative link-structure. Simply open a page of the &quot;mirrored&quot; website in your browser, and you can browse the site from link to link, as if you were viewing it online. HTTrack can also update an existing mirrored site, and resume interrupted downloads.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>httrack www.example.com/bob/</b></dt> 
<dd>mirror site www.example.com/bob/ and only this site</dd> 
<dt><b>httrack www.example.com/bob/ other.example.com/mike/ +*.com/*.jpg -mime:application/*</b></dt> 
<dd>mirror the two sites together (with shared links) and accept any .jpg files on .com sites</dd> 
<dt><b>httrack www.example.com/bob/bobby.html +* -r6</b></dt> 
 
<dt><b>httrack www.example.com/bob/bobby.html --spider -P proxy.example.com:8080</b></dt> 
 
<dt><b>httrack --update</b></dt> 
 
<dt><b>httrack</b></dt> 
 
<dt><b>httrack --continue</b></dt> 

</dl> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt>-O</dt> 
<dd>path for mirror/logfiles+cache (-O path_mirror[,path_cache_and_logfiles]) (--path &lt;param&gt;)</dd>
</dl> <h3>Action options:</h3>
<dl> 
<dt>-w</dt> 
<dd>*mirror web sites (--mirror)</dd> 
<dt>-W</dt> 
<dd>mirror web sites, semi-automatic (asks questions) (--mirror-wizard)</dd> 
<dt>-g</dt> 
<dd>just get files (saved in the current directory) (--get-files)</dd> 
<dt>-i</dt> 
<dd>continue an interrupted mirror using the cache (--continue)</dd> 
<dt>-Y</dt> 
<dd>mirror ALL links located in the first level pages (mirror links) (--mirrorlinks)</dd>
</dl> <h3>Proxy options:</h3>
<dl> 
<dt>-P</dt> 
<dd>proxy use (-P [socks5://|connect://][user:pass@]proxy:port) (--proxy &lt;param&gt;)</dd> 
<dt>-%f</dt> 
<dd>*use proxy for ftp (f0 don't use) (--httpproxy-ftp[=0])</dd> 
<dt>-%b</dt> 
<dd>use this local hostname to make/send requests (-%b hostname) (--bind &lt;param&gt;)</dd>
</dl> <h3>Limits options:</h3>
<dl> 
<dt>-rN</dt> 
<dd>set the mirror depth to N (* r9999) (--depth[=N])</dd> 
<dt>-%eN</dt> 
<dd>set the external links depth to N (* %e0) (--ext-depth[=N])</dd> 
<dt>-mN</dt> 
<dd>maximum file length for a non-html file (--max-files[=N])</dd> 
<dt>-mN,N2</dt> 
<dd>maximum file length for non html (N) and html (N2)</dd> 
<dt>-MN</dt> 
<dd>maximum overall size that can be uploaded/scanned (--max-size[=N])</dd> 
<dt>-EN</dt> 
<dd>maximum mirror time in seconds (60=1 minute, 3600=1 hour) (--max-time[=N])</dd> 
<dt>-AN</dt> 
<dd>maximum transfer rate in bytes/seconds (1000=1KB/s max) (--max-rate[=N])</dd> 
<dt>-%cN</dt> 
<dd>maximum number of connections/seconds (*%c5) (--connection-per-second[=N])</dd> 
<dt>-%G</dt> 
<dd>random pause of MIN[:MAX] seconds between files (e.g. %G5:10) (--pause &lt;param&gt;)</dd> 
<dt>-GN</dt> 
<dd>pause transfer if N bytes reached, and wait until lock file is deleted (--max-pause[=N])</dd>
</dl> <h3>Flow control:</h3>
<dl> 
<dt>-cN</dt> 
<dd>number of multiple connections (*c4) (--sockets[=N])</dd> 
<dt>-TN</dt> 
<dd>timeout, number of seconds after a non-responding link is shutdown; also bounds host name resolution (--timeout[=N])</dd> 
<dt>-RN</dt> 
<dd>number of retries, in case of timeout or non-fatal errors (*R1) (--retries[=N])</dd> 
<dt>-JN</dt> 
<dd>traffic jam control, minimum transfert rate (bytes/seconds) tolerated for a link (--min-rate[=N])</dd> 
<dt>-HN</dt> 
<dd>host is abandoned if: 0=never, 1=timeout, 2=slow, 3=timeout or slow (--host-control[=N])</dd>
</dl> <h3>Links options:</h3>
<dl> 
<dt>-%P</dt> 
<dd>*extended parsing, attempt to parse all links, even in unknown tags or Javascript (%P0 don't use) (--extended-parsing[=0])</dd> 
<dt>-n</dt> 
<dd>get non-html files 'near' an html file (ex: an image located outside) (--near)</dd> 
<dt>-t</dt> 
<dd>test all URLs (even forbidden ones) (--test)</dd> 
<dt>-%L</dt> 
<dd>&lt;file&gt; add all URL located in this text file (one URL per line) (--list &lt;param&gt;)</dd> 
<dt>-%S</dt> 
<dd>&lt;file&gt; add all scan rules located in this text file (one scan rule per line) (--urllist &lt;param&gt;)</dd> 
<dt>-%m</dt> 
<dd>seed the crawl from the site's sitemap (robots.txt Sitemap:, then /sitemap.xml); --sitemap-url URL names one explicitly. A sitemap you name, or one the site declares, is fetched even under robots.txt Disallow; only the guessed /sitemap.xml obeys it. The URLs found still pass every filter and scope rule (--sitemap)</dd>
</dl> <h3>Build options:</h3>
<dl> 
<dt>-NN</dt> 
<dd>structure type (0 *original structure, 1+: see below) (--structure[=N]) <br/> or user defined structure (-N &quot;%h%p/%n%q.%t&quot;, --structure or --user-structure) <br/> --structure takes one preset or template: -N1L0 clusters more short options, --structure=1L0 is refused</dd> 
<dt>-%N</dt> 
<dd>delayed type check, don't make any link test but wait for files download to start instead (experimental) (%N0 don't use, %N1 use for unknown extensions, * %N2 always use) (--delayed-type-check[=N])</dd> 
<dt>-%D</dt> 
<dd>cached delayed type check, don't wait for remote type during updates, to speedup them (%D0 wait, * %D1 don't wait) (--cached-delayed-type-check[=0])</dd> 
<dt>-%M</dt> 
<dd>generate a RFC MIME-encapsulated full-archive (.mht) (--mime-html[=0])</dd> 
<dt>-%Z</dt> 
<dd>after the mirror, rewrite each saved page with its stylesheets, scripts, images and fonts inlined as data: URIs, so any page opens by double-click anywhere (links between pages stay relative; audio and video stay links); --single-file-max-size N caps each asset (default 10485760 bytes). %M is the better container where a Chromium-family browser is a given: one archive, no base64 tax on text, a shared asset stored once (--single-file[=0])</dd> 
<dt>-%t</dt> 
<dd>keep the original file extension, don't rewrite it from the MIME type (%t0 rewrite)</dd> 
<dt>-LN</dt> 
<dd>long names (L1 *long names / L0 8-3 conversion / L2 ISO9660 compatible) (--long-names[=N])</dd> 
<dt>-KN</dt> 
<dd>keep original links (e.g. http://www.adr/link) (K0 *relative link, K absolute links, K4 original links, K3 absolute URI links, K5 transparent proxy link) (--keep-links[=N])</dd> 
<dt>-x</dt> 
<dd>replace external html links by error pages (--replace-external)</dd> 
<dt>-%x</dt> 
<dd>do not include any password for external password protected websites (%x0 include) (--disable-passwords[=0])</dd> 
<dt>-%q</dt> 
<dd>*include query string for local files (useless, for information purpose only) (%q0 don't include) (--include-query-string[=0])</dd> 
<dt>-%g</dt> 
<dd>strip query keys for dedup ([host/pattern=]key1,key2,...) (--strip-query &lt;param&gt;)</dd> 
<dt>-%C</dt> 
<dd>fold other hostnames of one site onto it ([scheme://]alias[,...]=[scheme://]host) (--host-alias &lt;param&gt;)</dd> 
<dt>-o</dt> 
<dd>*save the server's error pages (404..) (o0 discard them) (--generate-errors[=N])</dd> 
<dt>-X</dt> 
<dd>*purge old files after update (X0 keep delete) (--purge-old[=0])</dd> 
<dt>-%p</dt> 
<dd>preserve html files 'as is' (identical to '-K4 -%F &quot;&quot;') (--preserve)</dd> 
<dt>-%T</dt> 
<dd>links conversion to UTF-8 (--utf8-conversion[=0])</dd>
</dl> <h3>Spider options:</h3>
<dl> 
<dt>-bN</dt> 
<dd>accept cookies in cookies.txt (0=do not accept,* 1=accept) (--cookies[=N])</dd> 
<dt>-%K</dt> 
<dd>load extra cookies from a Netscape cookies.txt (--cookies-file &lt;param&gt;)</dd> 
<dt>-%Y</dt> 
<dd>explain which filter rule accepts or rejects a URL, then exit (--why &lt;param&gt;)</dd> 
<dt>-u</dt> 
<dd>check document type if unknown (cgi,asp..) (u0 don't check, * u1 check but /, u2 check always) (--check-type[=N])</dd> 
<dt>-j</dt> 
<dd>*parse scripts (j0 don't parse, bitmask: |1 parse default, |4 don't parse .js |8 don't be aggressive) (--parse-java[=N])</dd> 
<dt>-sN</dt> 
<dd>follow robots.txt and meta robots tags (0=never,1=sometimes,* 2=always, 3=always (even strict rules)) (--robots[=N])</dd> 
<dt>-%h</dt> 
<dd>force HTTP/1.0 requests (reduce update features, only for old servers or proxies) (--http-10[=0])</dd> 
<dt>-%k</dt> 
<dd>use keep-alive if possible, greately reducing latency for small files and test requests (%k0 don't use) (--keep-alive[=0])</dd> 
<dt>-%z</dt> 
<dd>do not request compressed content (%z0 request) (--disable-compression[=0])</dd> 
<dt>-%B</dt> 
<dd>tolerant requests (accept bogus responses on some servers, but not standard!) (--tolerant[=0])</dd> 
<dt>-%s</dt> 
<dd>update hacks: various hacks to limit re-transfers when updating (identical size, bogus response..) (--updatehack[=0])</dd> 
<dt>-%u</dt> 
<dd>url hacks: various hacks to limit duplicate URLs (strip //, www.foo.com==foo.com..) (--urlhack[=0]) <br/> opt out of one url-hack part: --keep-www-prefix (www.foo.com&lt;&gt;foo.com), --keep-double-slashes (//), --keep-query-order (?b&amp;a)</dd> 
<dt>-%A</dt> 
<dd>assume that a type (cgi,asp..) is always linked with a mime type (-%A php3,cgi=text/html;dat,bin=application/x-zip) (--assume &lt;param&gt;) <br/> shortcut: '--assume standard' is equivalent to -%A php2 php3 php4 php cgi asp jsp pl cfm nsf=text/html <br/> can also be used to force a specific file type: --assume foo.cgi=text/html</dd> 
<dt>-@iN</dt> 
<dd>internet protocol (0=both ipv6+ipv4, 4=ipv4 only, 6=ipv6 only) (--protocol[=N])</dd> 
<dt>-%w</dt> 
<dd>disable a specific external mime module (-%w httrack-plugin) (--disable-module &lt;param&gt;)</dd>
</dl> <h3>Browser ID:</h3>
<dl> 
<dt>-F</dt> 
<dd>user-agent field sent in HTTP headers (-F &quot;user-agent name&quot;) (--user-agent &lt;param&gt;)</dd> 
<dt>-%R</dt> 
<dd>default referer field sent in HTTP headers (--referer &lt;param&gt;)</dd> 
<dt>-%E</dt> 
<dd>from email address sent in HTTP headers (--from &lt;param&gt;)</dd> 
<dt>-%F</dt> 
<dd>footer string in Html code (-%F &quot;Mirrored from {url} on {date}&quot;; fields {addr} {path} {url} {date} {lastmodified} {version} {mime} {charset} {status} {size}, or legacy %s) (--footer &lt;param&gt;)</dd> 
<dt>-%l</dt> 
<dd>preferred language (-%l &quot;fr, en, jp, *&quot; (--language &lt;param&gt;)</dd> 
<dt>-%a</dt> 
<dd>accepted formats (-%a &quot;text/html,image/png;q=0.9,*/*;q=0.1&quot; (--accept &lt;param&gt;)</dd> 
<dt>-%X</dt> 
<dd>additional HTTP header line (-%X &quot;X-Magic: 42&quot; (--headers &lt;param&gt;)</dd>
</dl> <h3>Log, index, cache</h3>
<dl> 
<dt>-C</dt> 
<dd>create/use a cache for updates and retries (C0 no cache,C1 cache is prioritary,* C2 test update before) (--cache[=N])</dd> 
<dt>-k</dt> 
<dd>store all files in cache (not useful if files on disk) (--store-all-in-cache)</dd> 
<dt>-%r</dt> 
<dd>write an ISO-28500 WARC/1.1 archive; --warc-file NAME sets the output name, --warc-max-size N rotates segments past N bytes, --warc-cdx also writes a sorted CDXJ index, --wacz packages it all as a WACZ file (--warc)</dd> 
<dt>-%d</dt> 
<dd>write hts-changes.json listing what this crawl left new, changed, unchanged and gone compared to the previous mirror (--changes[=0])</dd> 
<dt>-%n</dt> 
<dd>do not re-download locally erased files (--do-not-recatch[=0])</dd> 
<dt>-%v</dt> 
<dd>display on screen filenames downloaded (in realtime) - * %v1 short version - %v2 full animation (--display[=N])</dd> 
<dt>-Q</dt> 
<dd>no log - quiet mode (--do-not-log)</dd> 
<dt>-q</dt> 
<dd>no questions - quiet mode (--quiet)</dd> 
<dt>-z</dt> 
<dd>log - extra infos (--extra-log)</dd> 
<dt>-Z</dt> 
<dd>log - debug (--debug-log)</dd> 
<dt>-v</dt> 
<dd>log on screen (--verbose)</dd> 
<dt>-f</dt> 
<dd>*log in files (--file-log)</dd> 
<dt>-f2</dt> 
<dd>one single log file (--single-log)</dd> 
<dt>-I</dt> 
<dd>*make an index (I0 don't make) (--index[=0])</dd> 
<dt>-%i</dt> 
<dd>make a top index for a project folder (* %i0 don't make) (--build-top-index[=0])</dd> 
<dt>-%I</dt> 
<dd>make an searchable index for this mirror (* %I0 don't make) (--search-index[=N])</dd>
</dl> <h3>Expert options:</h3>
<dl> 
<dt>-pN</dt> 
<dd>priority mode: (* p3) (--priority[=N]) <br/> p0 just scan, don't save anything (for checking links) <br/> p1 save only html files <br/> p2 save only non html files <br/> *p3 save all files <br/> p7 get html files before, then treat other files</dd> 
<dt>-S</dt> 
<dd>stay on the same directory (--stay-on-same-dir)</dd> 
<dt>-D</dt> 
<dd>*can only go down into subdirs (--can-go-down)</dd> 
<dt>-U</dt> 
<dd>can only go to upper directories (--can-go-up)</dd> 
<dt>-B</dt> 
<dd>can both go up&amp;down into the directory structure (--can-go-up-and-down)</dd> 
<dt>-a</dt> 
<dd>*stay on the same address (--stay-on-same-address)</dd> 
<dt>-d</dt> 
<dd>stay on the same principal domain (--stay-on-same-domain)</dd> 
<dt>-l</dt> 
<dd>stay on the same TLD (eg: .com) (--stay-on-same-tld)</dd> 
<dt>-e</dt> 
<dd>go everywhere on the web (--go-everywhere)</dd> 
<dt>-%H</dt> 
<dd>debug HTTP headers in logfile (--debug-headers)</dd>
</dl> <h3>Guru options: (do NOT use if possible)</h3>
<dl> 
<dt>-#test</dt> 
<dd>list engine self-tests (run one with -#test=NAME [args])</dd> 
<dt>-#C</dt> 
<dd>cache list (-#C '*.com/spider*.gif' (--debug-cache &lt;param&gt;)</dd> 
<dt>-#R</dt> 
<dd>cache repair (damaged cache) (--repair-cache)</dd> 
<dt>-#d</dt> 
<dd>debug parser (--debug-parsing)</dd> 
<dt>-#E</dt> 
<dd>extract new.zip cache meta-data in meta.zip</dd> 
<dt>-#f</dt> 
<dd>always flush log files (--advanced-flushlogs)</dd> 
<dt>-#FN</dt> 
<dd>maximum number of filters (--advanced-maxfilters[=N])</dd> 
<dt>-#h</dt> 
<dd>version info (--version)</dd> 
<dt>-#K</dt> 
<dd>scan stdin (debug) (--debug-scanstdin)</dd> 
<dt>-#L</dt> 
<dd>maximum number of links (-#L1000000) (--advanced-maxlinks[=N])</dd> 
<dt>-#p</dt> 
<dd>display ugly progress information (--advanced-progressinfo)</dd> 
<dt>-#P</dt> 
<dd>catch URL (--catch-url)</dd> 
<dt>-#T</dt> 
<dd>generate transfer ops. log every minutes (--debug-xfrstats)</dd> 
<dt>-#u</dt> 
<dd>wait time (--advanced-wait[=N])</dd> 
<dt>-#Z</dt> 
<dd>generate transfer rate statistics every minutes (--debug-ratestats)</dd>
</dl> <h3>Dangerous options: (do NOT use unless you exactly know what you are doing)</h3>
<dl> 
<dt>-%!</dt> 
<dd>bypass built-in security limits aimed to avoid bandwidth abuses (bandwidth, simultaneous connections) (--disable-security-limits[=0]) <br/> IMPORTANT NOTE: DANGEROUS OPTION, ONLY SUITABLE FOR EXPERTS <br/> USE IT WITH EXTREME CARE</dd>
</dl> <h3>Command-line specific options:</h3>
<dl> 
<dt>-V</dt> 
<dd>execute system command after each files ($0 is the filename: -V &quot;rm \$0&quot;) (--userdef-cmd &lt;param&gt;)</dd> 
<dt>-%W</dt> 
<dd>use an external library function as a wrapper (-%W myfoo.so[,myparameters]) (--callback &lt;param&gt;)</dd> 
<dt>-y</dt> 
<dd>go to background when suspended (y0 don't) (--background-on-suspend[=0])</dd>
</dl> <h3>Details: Option N</h3>
<dl> 
<dt>-N0</dt> 
<dd>Site-structure (default)</dd> 
<dt>-N1</dt> 
<dd>HTML in web/, images/other files in web/images/</dd> 
<dt>-N2</dt> 
<dd>HTML in web/HTML, images/other in web/images</dd> 
<dt>-N3</dt> 
<dd>HTML in web/, images/other in web/</dd> 
<dt>-N4</dt> 
<dd>HTML in web/, images/other in web/xxx, where xxx is the file extension (all gif will be placed onto web/gif, for example)</dd> 
<dt>-N5</dt> 
<dd>Images/other in web/xxx and HTML in web/HTML</dd> 
<dt>-N99</dt> 
<dd>All files in web/, with random names (gadget !)</dd> 
<dt>-N100</dt> 
<dd>Site-structure, without www.domain.xxx/</dd> 
<dt>-N101</dt> 
<dd>Identical to N1 except that &quot;web&quot; is replaced by the site's name</dd> 
<dt>-N102</dt> 
<dd>Identical to N2 except that &quot;web&quot; is replaced by the site's name</dd> 
<dt>-N103</dt> 
<dd>Identical to N3 except that &quot;web&quot; is replaced by the site's name</dd> 
<dt>-N104</dt> 
<dd>Identical to N4 except that &quot;web&quot; is replaced by the site's name</dd> 
<dt>-N105</dt> 
<dd>Identical to N5 except that &quot;web&quot; is replaced by the site's name</dd> 
<dt>-N199</dt> 
<dd>Identical to N99 except that &quot;web&quot; is replaced by the site's name</dd> 
<dt>-N1001</dt> 
<dd>Identical to N1 except that there is no &quot;web&quot; directory</dd> 
<dt>-N1002</dt> 
<dd>Identical to N2 except that there is no &quot;web&quot; directory</dd> 
<dt>-N1003</dt> 
<dd>Identical to N3 except that there is no &quot;web&quot; directory (option set for g option)</dd> 
<dt>-N1004</dt> 
<dd>Identical to N4 except that there is no &quot;web&quot; directory</dd> 
<dt>-N1005</dt> 
<dd>Identical to N5 except that there is no &quot;web&quot; directory</dd> 
<dt>-N1099</dt> 
<dd>Identical to N99 except that there is no &quot;web&quot; directory</dd>
</dl> <h3>Details: User-defined option N</h3>
<dl> 
<dt>-%n</dt> 
<dd>Name of file without file type (ex: image)</dd> 
<dt>-%N</dt> 
<dd>Name of file, including file type (ex: image.gif)</dd> 
<dt>-%t</dt> 
<dd>File type (ex: gif)</dd> 
<dt>-%p</dt> 
<dd>Path [without ending /] (ex: /someimages)</dd> 
<dt>-%h</dt> 
<dd>Host name (ex: www.example.com)</dd> 
<dt>-%M</dt> 
<dd>URL MD5 (128 bits, 32 ascii bytes)</dd> 
<dt>-%Q</dt> 
<dd>query string MD5 (128 bits, 32 ascii bytes)</dd> 
<dt>-%k</dt> 
<dd>full query string</dd> 
<dt>-%r</dt> 
<dd>protocol name (ex: http)</dd> 
<dt>-%q</dt> 
<dd>small query string MD5 (16 bits, 4 ascii bytes) <br/> '%s?' Short name version (ex: %sN)</dd> 
<dt>-%[param]</dt> 
<dd>param variable in query string</dd> 
<dt>-%[param:before:after:empty:notfound]</dt> 
<dd>advanced variable extraction</dd>
</dl> <h3>Details: User-defined option N and advanced variable extraction</h3>
<p>%[param:before:after:empty:notfound] <br/> param : parameter name <br/> before : string to prepend if the parameter was found <br/> after : string to append if the parameter was found <br/> notfound : string replacement if the parameter could not be found <br/> empty : string replacement if the parameter was empty <br/> all fields, except the first one (the parameter name), can be empty</p> <h3>Details: Option K</h3>
<dl> 
<dt>-K0</dt> 
<dd>foo.cgi?q=45 -&gt; foo4B54.html?q=45 (relative URI, default)</dd> 
<dt>-K</dt> 
<dd>-&gt; http://www.example.com/folder/foo.cgi?q=45 (absolute URL) (--keep-links[=N])</dd> 
<dt>-K3</dt> 
<dd>-&gt; /folder/foo.cgi?q=45 (absolute URI)</dd> 
<dt>-K4</dt> 
<dd>-&gt; foo.cgi?q=45 (original URL)</dd> 
<dt>-K5</dt> 
<dd>-&gt; http://www.example.com/folder/foo4B54.html?q=45 (transparent proxy URL)</dd>
</dl> <h3>Shortcuts:</h3>
<dl> 
<dt>--mirror</dt> 
<dd>&lt;URLs&gt; *make a mirror of site(s) (default)</dd> 
<dt>--get</dt> 
<dd>&lt;URLs&gt; get the files indicated, do not seek other URLs (-qg)</dd> 
<dt>--list</dt> 
<dd>&lt;text file&gt; add all URL located in this text file (-%L)</dd> 
<dt>--mirrorlinks</dt> 
<dd>&lt;URLs&gt; mirror all links in 1st level pages (-Y)</dd> 
<dt>--testlinks</dt> 
<dd>&lt;URLs&gt; test links in pages (-r1p0C0I0t)</dd> 
<dt>--spider</dt> 
<dd>&lt;URLs&gt; spider site(s), to test links: reports Errors &amp; Warnings (-p0C0I0t)</dd> 
<dt>--testsite</dt> 
<dd>&lt;URLs&gt; identical to --spider</dd> 
<dt>--skeleton</dt> 
<dd>&lt;URLs&gt; make a mirror, but gets only html files (-p1)</dd> 
<dt>--update</dt> 
<dd>update a mirror, without confirmation (-iC2)</dd> 
<dt>--continue</dt> 
<dd>continue a mirror, without confirmation (-iC1)</dd> 
<dt>--catchurl</dt> 
<dd>create a temporary proxy to capture an URL or a form post URL</dd> 
<dt>--clean</dt> 
<dd>erase cache &amp; log files</dd> 
<dt>--http10</dt> 
<dd>force http/1.0 requests (-%h)</dd>
</dl> <h3>Details: Option %W: External callbacks prototypes</h3> <h3>see htsdefines.h</h3> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>The mirror ran to the end, or stopped because it was asked to: a signal, the interactive shell, or a transfer budget set with <i>--max-time</i> or <i>--max-size</i>. Meeting a budget is the outcome that was asked for, not a failure, so it is not an abort even though the log file calls it one.</dd> 
<dt>3</dt> 
<dd>A mirror started and the engine gave up before the end: a full disk, a cache write failure, or a link table that hit the <i>-#L</i> cap. Unlike a time or size budget, that cap cuts short work that was asked for rather than granting it, which is why the two kinds of user-set limit report differently. The reason is in the log file, and what was mirrored before the abort is kept. This is the process exit status; the engine's own <i>exit_xh</i> is a separate channel with its own values, and the two are kept apart so that neither can be read as the other.</dd> 
<dt>1, 255</dt> 
<dd><b>httrack</b> refused the command line, or a cache operation it asked for failed. No mirror ran.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/httrack.conf</i></p>
<p>The system wide configuration file.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>HOME</dt> 
<dd>Is being used if you defined in /etc/httrack.conf the line <i>path ~/websites/#</i></dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Errors/Warnings are reported to <i>hts-log.txt</i> by default, or to stderr if the <i>-v</i> option was specified.</p> <h2>LIMITS</h2>
<p>These are the principals limits of HTTrack for that moment. Note that we did not heard about any other utility that would have solved them. <small>- Several scripts generating complex filenames may not find them (ex: img.src='image'+a+Mobj.dst+'.gif')</small> <small>- Cgi-bin links may not work properly in some cases (parameters needed). To avoid them: use filters like -*cgi-bin*</small></p> <h2>BUGS</h2>
<p>Please reports bugs to <b>&lt;bugs@httrack.com&gt;.</b> Include a complete, self-contained example that will allow the bug to be reproduced, and say which version of httrack you are using. Do not forget to detail options used, OS version, and any other information you deem necessary.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2026 Xavier Roche and other contributors</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
 <h2>AVAILABILITY</h2>
<p>The most recent released version of httrack can be found at: <b>https://www.httrack.com</b></p> <h2>AUTHOR</h2>
<p>Xavier Roche &lt;roche@httrack.com&gt;</p> <h2>SEE ALSO</h2>
<p>The <b>HTML</b> documentation (available online at <b>https://www.httrack.com/html/</b> ) contains more detailed information. Please also refer to the <b>httrack FAQ</b> (available online at <b>https://www.httrack.com/html/faq.html</b> )</p>
