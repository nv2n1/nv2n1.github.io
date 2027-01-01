---
title: "xlinks2(1)"
name: "xlinks2"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xlinks2/"
description: "links – lynx-like alternative character mode WWW browser"
---

<p>links – lynx-like alternative character mode WWW browser</p> <h2>SYNOPSIS</h2>
<pre><code>links2 [options] URL</code></pre><h2>DESCRIPTION</h2>
<p><b>links2</b> is a text mode WWW browser with ncurses interface, supporting colors, correct table rendering, background downloading, menu driven configuration interface and slim code.</p>
<p>Frames are supported. You can have different file formats associated with external viewers. mailto: and telnet: are supported via external clients.</p>
<p><i>links2</i> can handle local (file://) or remote (http:// or ftp://) URLs.</p> <h2>OPTIONS</h2>
<p>Most options can be set in the user interface or config file, so usually you do not need to care about them.</p>

<dl> 
<dt><b>-help</b></dt> 
<dd>Print a help screen  </dd> 
<dt><b>-version</b></dt> 
<dd>Prints the <i>links</i> version number and exit.  </dd> 
<dt><b>-lookup </b><i>&lt;hostname&gt;</i></dt> 
<dd>Does name lookup, like command &quot;host&quot;.  </dd> 
<dt><b>-g</b></dt> 
<dd>Run Links2 in graphics mode. If not given, Links2 will run in text mode. Running in graphics mode means that Links2 will probe all compiled‐in graphics devices and run on the first found. If none found, links2 will not run in graphics mode. This option works only if ‐‐enable‐graphics was given to ./configure.  </dd> 
<dt><b>-no-g</b></dt> 
<dd>Run in text mode (overrides previous -g).  </dd> 
<dt><b>-driver </b><i>&lt;driver name&gt;</i></dt> 
<dd>Graphics driver to use. Drivers are: x, svgalib, fb, directfb, pmshell, atheos. List of drivers will be shown if you give it an unknown driver. Available drivers depend on your operating system and available libraries.  </dd> 
<dt><b>-mode </b><i>&lt;parameter&gt;</i></dt> 
<dd>Pass a parameter to the graphics driver. On SVGAlib, this is widthxheightxdepth, (where depth is 16, 256, 32K, 64K, 16M or 16M32) and defines the graphics mode, on X the format is WIDTHxHEIGHT and defines the window size.  </dd> 
<dt><b>-display </b><i>&lt;x-display&gt;</i></dt> 
<dd>Set Xwindow display.  </dd> 
<dt><b>-force-html</b></dt> 
<dd>Treat files with unknown type as html rather than text. (can be toggled with '\' key)  </dd> 
<dt><b>-source </b><i>&lt;url&gt;</i></dt> 
<dd>Write unformatted data stream to stdout.  </dd> 
<dt><b>-dump </b><i>&lt;url&gt;</i></dt> 
<dd>Write formatted document to stdout.  </dd> 
<dt><b>-width </b><i>&lt;number&gt;</i></dt> 
<dd>For dump, document will be formatted to this screen width (but it can still exceed it if lines can't be broken).  </dd> 
<dt><b>-codepage </b><i>&lt;codepage&gt;</i></dt> 
<dd>For dump, convert output to specified character set -- for example iso-8859-2, windows-1250.  </dd> 
<dt><b>-anonymous</b></dt> 
<dd>Restrict links so that it can run on an anonymous account. No local file browsing. No downloads. Executing of viewers is allowed, but user can't add or modify entries in association table.  </dd> 
<dt><b>-no-connect</b></dt> 
<dd>Runs links2 as a separate instance - instead of connecting to existing instance.  </dd> 
<dt><b>-download-dir </b><i>&lt;path&gt;</i></dt> 
<dd>Default download directory. (default: actual dir)  </dd> 
<dt><b>-language </b><i>&lt;language&gt;</i></dt> 
<dd>Set user interface language.  </dd> 
<dt><b>-max-connections </b><i>&lt;max&gt;</i></dt> 
<dd>Maximum number of concurrent connections. (default: 10)  </dd> 
<dt><b>-max-connections-to-host </b><i>&lt;max&gt;</i></dt> 
<dd>Maximum number of concurrent connection to a given host. (default: 2)  </dd> 
<dt><b>-retries </b><i>&lt;retry&gt;</i></dt> 
<dd>Number of retries. (default: 3)  </dd> 
<dt><b>-receive-timeout </b><i>&lt;sec&gt;</i></dt> 
<dd>Timeout on receive. (default: 120)  </dd> 
<dt><b>-unrestartable-receive-timeout </b><i>&lt;sec&gt;</i></dt> 
<dd>Timeout on non restartable connections. (default: 600)  </dd> 
<dt><b>-timeout-when-trying-multiple-addresses </b><i>&lt;sec&gt;</i></dt> 
<dd>Timeout for connection when trying multiple addresses or when resuming a keepalive connection. (default: 3)  </dd> 
<dt><b>-bind-address </b><i>&lt;ip address or interface name&gt;</i></dt> 
<dd>Use a specific local IP address.  </dd> 
<dt><b>-bind-address-ipv6 </b><i>&lt;ipv6 address or interface name&gt;</i></dt> 
<dd>Use a specific local IPv6 address.  </dd> 
<dt><b>-no-libevent</b></dt> 
<dd>Don't use libevent library.  </dd> 
<dt><b>-no-openmp</b></dt> 
<dd>Don't use OpenMP.  </dd> 
<dt><b>-download-utime </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Set time of downloaded files to last modification time reported by server.  </dd> 
<dt><b>-format-cache-size </b><i>&lt;num&gt;</i></dt> 
<dd>Number of formatted document pages cached. (default: 5)  </dd> 
<dt><b>-memory-cache-size </b><i>&lt;bytes&gt;</i></dt> 
<dd>Cache memory in bytes. (default: 1048576)  </dd> 
<dt><b>-image-cache-size </b><i>&lt;bytes&gt;</i></dt> 
<dd>Cache memory in bytes. (default: 1048576)  </dd> 
<dt><b>-font-cache-size </b><i>&lt;bytes&gt;</i></dt> 
<dd>Cache memory in bytes. (default: 2097152)  </dd> 
<dt><b>-aggressive-cache </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Always cache everything regardless of server's caching recomendations. Many servers deny caching even if their content is not changing just to get more hits and more money from ads.  </dd> 
<dt><b>-address-preference </b><i>&lt;0&gt;/&lt;1&gt;/&lt;2&gt;/&lt;3&gt;/&lt;4&gt;</i></dt> 
<dd>(default 0) 0 - use system default. 1 - prefer IPv4. 2 - prefer IPv6. 3 - use only IPv4. 4 - use only IPv6.  </dd> 
<dt><b>-http-proxy </b><i>&lt;host:port&gt;</i></dt> 
<dd>Host and port number of the HTTP proxy, or blank. (default: blank)  </dd> 
<dt><b>-ftp-proxy </b><i>&lt;host:port&gt;</i></dt> 
<dd>Host and port number of the FTP proxy, or blank. (default: blank)  </dd> 
<dt><b>-https-proxy </b><i>&lt;host:port&gt;</i></dt> 
<dd>Host and port number of the HTTPS proxy, or blank. (default: blank)  </dd> 
<dt><b>-socks-proxy </b><i>&lt;user@host:port&gt;</i></dt> 
<dd>Userid, host and port of Socks4a, or blank. (default: blank)  </dd> 
<dt><b>-append-text-to-dns-lookups </b><i>&lt;text&gt;</i></dt> 
<dd>Append text to dns lookups. It is useful for specifying fixed tor exit node. (default: blank)  </dd> 
<dt><b>-no-proxy-domains </b><i>&lt;domain,domain...&gt;</i></dt> 
<dd>No proxy for specified domains. (default: blank)  </dd> 
<dt><b>-only-proxies </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>&quot;1&quot; causes that Links won't initiate any non-proxy connection. It is useful for anonymization with tor or similar networks.  </dd> 
<dt><b>-ssl.certificates </b><i>&lt;0&gt;/&lt;1&gt;/&lt;2&gt;</i></dt> 
<dd>(default 1) 0 - ignore invalid certificate. 1 - warn on invalid certificate. 2 - reject invalid certificate.  </dd> 
<dt><b>-ssl.builtin-certificates </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>(default 0; on DOS and OpenVMS default 1) Use built-in certificates instead of system certificates.  </dd> 
<dt><b>-ssl.client-cert-key </b><i>&lt;filename&gt;</i></dt> 
<dd>Name of the PEM encoded file with the user private key for client certificate authentication.  </dd> 
<dt><b>-ssl.client-cert-crt </b><i>&lt;filename&gt;</i></dt> 
<dd>Name of the PEM encoded file with the user certificate for client certificate authentication.  </dd> 
<dt><b>-ssl.client-cert-password </b><i>&lt;text&gt;</i></dt> 
<dd>Password for the user private key.  </dd> 
<dt><b>-async-dns </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Asynchronous DNS resolver on(1)/off(0).  </dd> 
<dt><b>-dns-over-https </b><i>&lt;url&gt;</i></dt> 
<dd>DNS over HTTPS url.  </dd> 
<dt><b>-http-bugs.http10 </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>(default 0) &quot;1&quot; forces using only HTTP/1.0 protocol. (useful for buggy servers that claim to be HTTP/1.1 compliant but are not) &quot;0&quot; enables using both HTTP/1.0 and HTTP/1.1.  </dd> 
<dt><b>-http-bugs.allow-blacklist </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>(default 1) &quot;1&quot; defaults to using list of servers that have broken HTTP/1.1 support. When links2 finds such server, it will retry the request with HTTP/1.0.  </dd> 
<dt><b>-http-bugs.bug-no-accept-charset </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>(default 0) Do not send Accept-Charset field of HTTP header. Because it is too long some servers will deny the request. Other servers will convert content to plain ascii when Accept-Charset is missing.  </dd> 
<dt><b>-http-bugs.no-compression </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>(default 0) &quot;1&quot; causes that links won't advertise HTTP compression support (but it will still accept compressed data). Use it when you communicate with server that has broken compression support.  </dd> 
<dt><b>-http-bugs.retry-internal-errors </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>(default 0) Retry on internal server errors (50x).  </dd> 
<dt><b>-http.fake-firefox </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>(default 0) Fake that the browser is Firefox in the HTTP header.  </dd> 
<dt><b>-http.do-not-track </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>(default 0) Send &quot;do not track&quot; request in the HTTP header.  </dd> 
<dt><b>-http.referer </b><i>&lt;0&gt;/&lt;1&gt;/&lt;2&gt;/&lt;3&gt;/&lt;4&gt;</i></dt> 
<dd>(default 0) 0 - do not send referer. 1 - send the requested URL as referer. 2 - send fake referer. 3 - send real referer. 4 - send real referer only to the same server.  </dd> 
<dt><b>-http.fake-referer </b><i>&lt;string&gt;</i></dt> 
<dd>Fake referer value.  </dd> 
<dt><b>-http.fake-user-agent </b><i>&lt;string&gt;</i></dt> 
<dd>Fake user agent value.  </dd> 
<dt><b>-http.extra-header </b><i>&lt;string&gt;</i></dt> 
<dd>Extra string added to HTTP header.  </dd> 
<dt><b>-ftp.anonymous-password </b><i>&lt;string&gt;</i></dt> 
<dd>Password for anonymous ftp access.  </dd> 
<dt><b>-ftp.use-passive </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Use ftp PASV command to bypass firewalls.  </dd> 
<dt><b>-ftp.use-erpt-epsv </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Use EPRT and EPSV commands instead of PORT and PASV.  </dd> 
<dt><b>-ftp.set-iptos </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Set IP Type-of-service to high throughput on ftp connections.  </dd> 
<dt><b>-smb.allow-hyperlinks-to-smb </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Allow hyperlinks to SMB protocol. Disabling this improves security, because internet sites cannot exploit possible bugs in the SMB client.  </dd> 
<dt><b>-menu-font-size </b><i>&lt;size&gt;</i></dt> 
<dd>Size of font in menu.  </dd> 
<dt><b>-menu-background-color </b><i>0xRRGGBB</i></dt> 
<dd>Set menu background color in graphics mode. RRGGBB are hex.  </dd> 
<dt><b>-menu-foreground-color </b><i>0xRRGGBB</i></dt> 
<dd>Set menu foreground color in graphics mode. RRGGBB are hex.  </dd> 
<dt><b>-scroll-bar-area-color </b><i>0xRRGGBB</i></dt> 
<dd>Set color of scroll bar area. RRGGBB are hex.  </dd> 
<dt><b>-scroll-bar-bar-color </b><i>0xRRGGBB</i></dt> 
<dd>Set color of scroll bar. RRGGBB are hex.  </dd> 
<dt><b>-scroll-bar-frame-color </b><i>0xRRGGBB</i></dt> 
<dd>Set color of scroll bar frame. RRGGBB are hex.  </dd> 
<dt><b>-bookmarks-file </b><i>&lt;file&gt;</i></dt> 
<dd>File to store bookmarks.  </dd> 
<dt><b>-bookmarks-codepage </b><i>&lt;codepage&gt;</i></dt> 
<dd>Character set of bookmarks file.  </dd> 
<dt><b>-save-url-history </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Save URL history on exit.  </dd> 
<dt><b>-enable-cookies </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Enable cookies.  </dd> 
<dt><b>-save-cookies </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Save cookies on exit.  </dd> 
<dt><b>-max-cookie-age </b><i>&lt;fp-value&gt;</i></dt> 
<dd>Maximum cookie age in days. 0 - unlimited  </dd> 
<dt><b>-display-red-gamma </b><i>&lt;fp-value&gt;</i></dt> 
<dd>Red gamma of display. (default 2.2)  </dd> 
<dt><b>-display-green-gamma </b><i>&lt;fp-value&gt;</i></dt> 
<dd>Green gamma of display. (default 2.2)  </dd> 
<dt><b>-display-blue-gamma </b><i>&lt;fp-value&gt;</i></dt> 
<dd>Blue gamma of display. (default 2.2)  </dd> 
<dt><b>-user-gamma </b><i>&lt;fp-value&gt;</i></dt> 
<dd>Additional gamma. (default 1)  </dd> 
<dt><b>-bfu-aspect </b><i>&lt;fp-value&gt;</i></dt> 
<dd>Display aspect ration.  </dd> 
<dt><b>-dither-letters </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Do letter dithering.  </dd> 
<dt><b>-dither-images </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Do image dithering.  </dd> 
<dt><b>-display-optimize </b><i>&lt;0&gt;/&lt;1&gt;/&lt;2&gt;</i></dt> 
<dd>Optimize for CRT (0), LCD RGB (1), LCD BGR (2).  </dd> 
<dt><b>-gamma-correction </b><i>&lt;0&gt;/&lt;1&gt;/&lt;2&gt;</i></dt> 
<dd>Type of gamma correction: (default 2) 0 - 8-bit (fast). 1 - 16-bit (slow). 2 - automatically detect according to speed of FPU.  </dd> 
<dt><b>-overwrite-instead-of-scroll </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Overwrite the screen instead of scrolling it (valid for svgalib and framebuffer). Overwriting may or may not be faster, depending on hardware.  </dd> 
<dt><b>-font </b><i>&lt;file&gt;</i></dt> 
<dd>Font file for normal text.  </dd> 
<dt><b>-font-bold </b><i>&lt;file&gt;</i></dt> 
<dd>Font file for bold text.  </dd> 
<dt><b>-font-monospaced </b><i>&lt;file&gt;</i></dt> 
<dd>Font file for monospaced text.  </dd> 
<dt><b>-font-monospaced-bold </b><i>&lt;file&gt;</i></dt> 
<dd>Font file for monospaced bold text.  </dd> 
<dt><b>-font-italic </b><i>&lt;file&gt;</i></dt> 
<dd>Font file for italic text.  </dd> 
<dt><b>-font-italic-bold </b><i>&lt;file&gt;</i></dt> 
<dd>Font file for italic bold text.  </dd> 
<dt><b>-font-monospaced-italic </b><i>&lt;file&gt;</i></dt> 
<dd>Font file for monospaced italic text.  </dd> 
<dt><b>-font-monospaced-italic-bold </b><i>&lt;file&gt;</i></dt> 
<dd>Font file for monospaced italc bold text.  </dd> 
<dt><b>-html-assume-codepage </b><i>&lt;codepage&gt;</i></dt> 
<dd>Use the given codepage when the webpage did not specify its codepage. (default: ISO 8859-1)  </dd> 
<dt><b>-html-hard-assume </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Use always character set from &quot;-html-assume-codepage&quot; no matter what server sent.  </dd> 
<dt><b>-html-tables </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Render tables. (0) causes tables being rendered like in lynx.  </dd> 
<dt><b>-html-frames </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Render frames. (0) causes frames rendered like in lynx.  </dd> 
<dt><b>-html-break-long-lines </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Break long lines in &lt;pre&gt; sections.  </dd> 
<dt><b>-html-images </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Display links to unnamed images as [IMG]  </dd> 
<dt><b>-html-image-names </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Display filename of an image instead of [IMG].  </dd> 
<dt><b>-html-display-images </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Display images in graphics mode.  </dd> 
<dt><b>-html-image-scale </b><i>&lt;percent&gt;</i></dt> 
<dd>Scale images in graphics mode.  </dd> 
<dt><b>-html-bare-image-autoscale </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Autoscale images displayed in full screen.  </dd> 
<dt><b>-html-numbered-links </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Number links in text mode. Allow quick link selection by typing link number and enter.  </dd> 
<dt><b>-html-table-order </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>In text mode, walk through table by rows (0) or columns (1).  </dd> 
<dt><b>-html-auto-refresh </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Process refresh to other page (1), or display link to that page (0).  </dd> 
<dt><b>-html-target-in-new-window </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Allow opening new windows from html.  </dd> 
<dt><b>-html-margin </b><i>&lt;number of spaces&gt;</i></dt> 
<dd>Margin in text mode.  </dd> 
<dt><b>-html-user-font-size </b><i>&lt;size&gt;</i></dt> 
<dd>Size of font on pages in graphics mode.  </dd> 
<dt><b>-html-text-color </b><i>&lt;0&gt;-&lt;15&gt;</i></dt> 
<dd>Text color in text mode.  </dd> 
<dt><b>-html-link-color </b><i>&lt;0&gt;-&lt;15&gt;</i></dt> 
<dd>Link color in text mode.  </dd> 
<dt><b>-html-background-color </b><i>&lt;0&gt;-&lt;7&gt;</i></dt> 
<dd>Background color in text mode.  </dd> 
<dt><b>-html-ignore-document-color </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Ignore colors specified in html document in text mode.  </dd> 
<dt><b>-html-g-text-color </b><i>0xRRGGBB</i></dt> 
<dd>Text color in graphics mode.  </dd> 
<dt><b>-html-g-link-color </b><i>0xRRGGBB</i></dt> 
<dd>Link color in graphics mode.  </dd> 
<dt><b>-html-g-background-color </b><i>0xRRGGBB</i></dt> 
<dd>Background color in graphics mode.  </dd> 
<dt><b>-html-g-ignore-document-color </b><i>&lt;0&gt;/&lt;1&gt;</i></dt> 
<dd>Ignore colors specified in html document in graphics mode.  </dd>
</dl>
<p>More options can be seen with links2 -h</p>
 <h2>NAVIGATION KEYS</h2>
<p>The keys you may use while navigating are</p>
<dl> 
<dt><b>ESC</b></dt> 
<dd>menu/escape</dd> 
<dt><b>F9</b></dt> 
<dd>menu</dd> 
<dt><b>F10</b></dt> 
<dd>file menu</dd> 
<dt><b>TAB</b></dt> 
<dd>next frame</dd> 
<dt><b>PGDN</b></dt> 
<dd>page down</dd> 
<dt><b>Space</b></dt> 
<dd>page down</dd> 
<dt><b>PGUP</b></dt> 
<dd>page up</dd> 
<dt><b>b</b></dt> 
<dd>page up</dd> 
<dt><b>CursorDOWN</b></dt> 
<dd>next link/down</dd> 
<dt><b>CursorUP</b></dt> 
<dd>prev link/up</dd> 
<dt><b>INS</b></dt> 
<dd>scroll up</dd> 
<dt><b>^P</b></dt> 
<dd>scroll up</dd> 
<dt><b>DEL</b></dt> 
<dd>scroll down</dd> 
<dt><b>^N</b></dt> 
<dd>scroll down</dd> 
<dt><b>[</b></dt> 
<dd>scroll left</dd> 
<dt><b>]</b></dt> 
<dd>scroll right</dd> 
<dt><b>HOME</b></dt> 
<dd>home</dd> 
<dt><b>END</b></dt> 
<dd>end of page</dd> 
<dt><b>CursorRIGHT</b></dt> 
<dd>enter link/press button</dd> 
<dt><b>ENTER</b></dt> 
<dd>enter link/press button</dd> 
<dt><b>CursorLEFT</b></dt> 
<dd>go back</dd> 
<dt><b>d</b></dt> 
<dd>download link</dd> 
<dt><b>/</b></dt> 
<dd>search in the page</dd> 
<dt><b>?</b></dt> 
<dd>search back in the page</dd> 
<dt><b>n</b></dt> 
<dd>find next match</dd> 
<dt><b>N</b></dt> 
<dd>find next match backwards</dd> 
<dt><b>f</b></dt> 
<dd>zoom actual frame</dd> 
<dt><b>^R</b></dt> 
<dd>reload page</dd> 
<dt><b>g</b></dt> 
<dd>go to URL</dd> 
<dt><b>G</b></dt> 
<dd>edit the current URL and goto the result</dd> 
<dt><b>^G</b></dt> 
<dd>edit the current link and goto the result</dd> 
<dt><b>s</b></dt> 
<dd>bookmark manager</dd> 
<dt><b>q</b></dt> 
<dd>quit, close window if more windows are open</dd> 
<dt><b>Q</b></dt> 
<dd>quit without asking</dd> 
<dt><b>=</b></dt> 
<dd>document information</dd> 
<dt><b>\</b></dt> 
<dd>toggle HTML source/rendered view  </dd>
</dl> <h2>EDITING KEYS</h2>
<p>The following keys can be used while editing a line/jumping to a URL:</p>
<dl> 
<dt><b>CursorRIGHT</b></dt> 
<dd>move right</dd> 
<dt><b>CursorLEFT</b></dt> 
<dd>move left</dd> 
<dt><b>HOME</b></dt> 
<dd>jump at the beginning</dd> 
<dt><b>^A</b></dt> 
<dd>jump at the beginning</dd> 
<dt><b>END</b></dt> 
<dd>jump at the end</dd> 
<dt><b>^E</b></dt> 
<dd>jump at the end</dd> 
<dt><b>^X</b></dt> 
<dd>cut to clipboard (text mode only)</dd> 
<dt><b>^B</b></dt> 
<dd>copy to clipboard</dd> 
<dt><b>^INS</b></dt> 
<dd>copy to clipboard</dd> 
<dt><b>^V</b></dt> 
<dd>paste from clipboard (text mode only)</dd> 
<dt><b>ENTER</b></dt> 
<dd>enter line</dd> 
<dt><b>BACKSPACE</b></dt> 
<dd>delete back character</dd> 
<dt><b>^H</b></dt> 
<dd>delete back character</dd> 
<dt><b>DEL</b></dt> 
<dd>delete character</dd> 
<dt><b>^D</b></dt> 
<dd>delete character</dd> 
<dt><b>^U</b></dt> 
<dd>delete from beginning of the line</dd> 
<dt><b>^K</b></dt> 
<dd>delete to the end of the line</dd> 
<dt><b>^W</b></dt> 
<dd>auto complete line      </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.links2/links.cfg</dt> 
<dd>Per‐user configfile, automatically created by <b>links2.</b></dd>
</dl> <h2>PLATFORMS</h2>
<p><b>links2</b> is known to work on Linux, FreeBSD, Solaris, IRIX, HPUX, Digital Unix, AIX, OS/2, BeOS and Win32.</p> <h2>BUGS</h2>
<p>Can't connect to some FTP servers (Novell, NT). Connection stays in &quot;Request sent&quot; state.</p>
<p>Frames don't work if there's more frames with same name. Turn them off in such case.</p>
<p>You can't upload large files; it takes _lots_ of memory.</p>
<p>You shouldn't press '^Z' when you are in a viewer</p>
<p>Please report any other bugs you find to Mikulas Patocka &lt;mikulas@artax.karlin.mff.cuni.cz&gt;</p>
 <h2>LICENSE</h2>
<p><b>links2</b> is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
 <h2>AUTHOR</h2>
<p><i>links2</i> was written by <b>Mikulas Patocka, Karel 'Clock' Kulhavy, Petr 'Brain' Kulhavy, and Martin 'PerM' Pergel.</b> See file <i>AUTHORS</i> for a list of people contributing to this project.</p>
<p>The homepage of links2 can be found at <b>http://links.twibright.com/</b></p>
<p>This manual page was written by Peter Gervai &lt;grin@tolna.net&gt;, using excerpts from a (yet?) unknown <i>links2</i> fan for the Debian GNU/Linux system (but may be used by others). Updated by Karel Kulhavy.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1), <b><a href="/docs/linux/man/1-w3m/">w3m</a></b>(1)</p>
