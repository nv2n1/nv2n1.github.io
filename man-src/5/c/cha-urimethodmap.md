---
title: "cha-urimethodmap(5)"
name: "cha-urimethodmap"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cha-urimethodmap/"
description: "cha-urimethodmap"
---

<h2>URI method map support in Chawan</h2>
<p>Chawan can be used to map unrecognized protocols to known protocols using the <i>urimethodmap</i> format.</p>
<p>The main use case for this is implementing handlers to protocols unknown to Chawan through a protocol that the browser does understand.</p> <h3>Search path</h3>
<p>The search path for urimethodmap files can be overridden using the configuration variable external.urimethodmap.</p>
<p>The default search path for urimethodmap files is:</p>
<dl> 
 
<dd> <pre>$CHA_DIR/urimethodmap:$HOME/.urimethodmap:/etc/urimethodmap
    </pre> </dd>
</dl> <h3>Format</h3>
<p>The urimethodmap format is taken 1:1 from w3m, with some modifications to the interpretation of templates.</p>
<p>A rough attempt at the formal description of this:</p>
<dl> 
 
<dd> <pre>URIMethodMap-File = *URIMethodMap-line
URIMethodMap-Line = Comment / URIMethodMap-Entry
URIMethodMap-Entry = Protocol *WHITESPACE Template *WHITESPACE CR
Protocol = 1*CHAR COLON
Template = [see below]
Comment = *WHITESPACE CR / &quot;#&quot; *CHAR CR
    </pre> </dd>
</dl>
<p>Note that an ASCII colon sign (:) must be present after the protocol name. However, the whitespace may be omitted.</p>
<p>Examples:</p>
<dl> 
 
<dd> <pre># This is ok:
protocol:	/cgi-bin/interpret-protocol?%s
# This is ok too:
protocol:/cgi-bin/interpret-protocol?%s
# Spaces and tabs are both allowed, so this is also ok:
protocol:	/cgi-bin/interpret-protocol?%s
# However, this is incorrect, because the colon sign is missing:
protocol	/cgi-bin/interpret-protocol?%s
    </pre> </dd>
</dl>
<p>The redirection template is the target URL. If the string %s is contained in the template, it will be replaced by the target URL.</p>
<p>For compatibility with w3m, templates starting with /cgi-bin/ and file:/cgi-bin/ are special-cased and the starting string is replaced with cgi-bin:. So for example, the template /cgi-bin/w3mdict.cgi is the same as cgi-bin:w3mdict.cgi (and so is file:/cgi-bin/w3mdict.cgi).</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># The following are the same in Chawan
protocol:	/cgi-bin/interpret-protocol?%s
protocol:	file:/cgi-bin/interpret-protocol?%s
# Note: this last entry does not work in w3m.
protocol:	cgi-bin:interpret-protocol?%s
    </pre> </dd>
</dl>
<p>Note however that absolute paths to cgi scripts are NOT special cased, so e.g. file:///usr/local/libexec/w3m/cgi-bin/w3mdict.cgi will simply open w3mdict.cgi in the file viewer. (Unlike in w3m, where it could run w3mdict.cgi depending on the user’s configuration.)</p> <h3>Examples</h3>
<p>Following lines should be specified in $CHA_DIR/urimethodmap (where $CHA_DIR is either ~/.chawan or ~/.config/chawan depending on where your config.toml is).</p> <h3>magnet.cgi</h3>
<dl> 
 
<dd> <pre># Use the `magnet.cgi` CGI shell script to pass magnet links to Transmission.
magnet:		/cgi-bin/magnet.cgi?%s
    </pre> </dd>
</dl>
<p>magnet.cgi can be found in the bonus/ directory. You can also write a local CGI wrapper to pass the links to your BitTorrent client of choice.</p> <h3>dict</h3>
<p>In w3m, urimethodmap is commonly (ab)used to define shorthands for CGI scripts.</p>
<p>This works in Chawan too; for an example, you could define a tl: shorthand like this:</p>
<dl> 
 
<dd> <pre># (trans.cgi is a script you can find and study in the bonus/ directory.)
tl:		/cgi-bin/trans.cgi?%s
    </pre> </dd>
</dl>
<p>Then, you could open the translation of any word using tl:word.</p>
<p>Note however that Chawan has a more powerful facility for substitution shorthands like this in the form of omni-rules. So if you want to redirect to an online dictionary site with tl:word instead of providing a local CGI interface, it is easier to just use omni-rules instead of urimethodmap + local CGI redirection.</p> <h3>See also</h3>
<p><b>cha</b>(1) <b>cha-cgi</b>(5)</p>
