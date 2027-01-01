---
title: "Devel::Cover::Report::Vim(3)"
name: "devel-cover-report-vim"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-report-vim/"
description: "Devel::Cover::Report::Vim – Backend for displaying coverage data in Vim"
---

<p>Devel::Cover::Report::Vim – Backend for displaying coverage data in Vim</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> cover -report vim</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a reporting mechanism for displaying coverage data in Vim. It is designed to be called from the &quot;cover&quot; program.</p>
<p>By default, the output of this report is a file named &quot;coverage.vim&quot; in the directory of the coverage database. To use it, run</p>

<pre> :so cover_db/coverage.vim
</pre>
<p>and you should see signs in the left column indicating the coverage status of that line.</p>
<p>The signs are as follows:</p>

<pre> P - Pod coverage
 S - Statement coverage
 R - Subroutine coverage
 B - Branch coverage
 C - Condition coverage
</pre>
<p>The last of the criteria, in the order given above, is the one which is displayed. Correctly covered criteria are shown in green. Incorrectly covered criteria are shown in red. Any incorrectly covered criterion will override a correctly covered criterion.</p>
<p>If the coverage for the file being displayed is out of date the function called <b>CoverageOld()</b> is called and passed the name of the file. Similarly, for current coverage data file CoverageValid is called.</p>
<p>Signs may be overridden in a file named devel-cover.vim located somewhere underneath the ~/.vim directory.</p>
<p>For example, I use the solarized theme and keep the following commands in my local configuration file ~/.vim/local/devel-cover.vim:</p>

<pre> let s:fg_cover = &quot;#859900&quot;
 let s:fg_error = &quot;#dc322f&quot;
 let s:bg_valid = &quot;#073642&quot;
 let s:bg_old   = &quot;#342a2a&quot;
 let s:types = [ &quot;pod&quot;, &quot;subroutine&quot;, &quot;statement&quot;, &quot;branch&quot;, &quot;condition&quot;, ]
 for s:type in s:types
     exe &quot;highlight cov_&quot; . s:type .       &quot; ctermbg=1 cterm=bold gui=NONE guifg=&quot; . s:fg_cover
     exe &quot;highlight cov_&quot; . s:type . &quot;_error ctermbg=1 cterm=bold gui=NONE guifg=&quot; . s:fg_error
 endfor
 exe &quot;highlight SignColumn ctermbg=0 guibg=&quot; . s:bg_valid
 &quot; highlight cov ctermbg=8 guibg=#002b36
 &quot; highlight err ctermbg=0 guibg=#073642
 function! s:set_bg(bg)
     for s:type in s:types
         exe &quot;highlight cov_&quot; . s:type .       &quot; guibg=&quot; . a:bg
         exe &quot;highlight cov_&quot; . s:type . &quot;_error guibg=&quot; . a:bg
     endfor
     exe &quot;highlight SignColumn ctermbg=0 guibg=&quot; . a:bg
 endfunction
 function! CoverageValid(filename)
     call s:set_bg(s:bg_valid)
 endfunction
 function! CoverageOld(filename)
     call s:set_bg(s:bg_old)
 endfunction
</pre>
<p>This configuration sets the background colour of the signs to a dark red when the coverage data is out of date.</p>
<p>coverage.vim adds two user commands: :Cov and :Uncov which can be used to toggle the state of coverage signs.</p>
<p>The idea and the vim template is shamelessly stolen from Simplecov-Vim. See https://github.com/nyarly/Simplecov-Vim</p> <h2>SEE ALSO</h2>
<pre> Devel::Cover
 Simplecov-Vim (https://github.com/nyarly/Simplecov-Vim)
</pre> <h2>LICENCE</h2>
<p>Copyright 2012-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
<p>The template is copied from Simplecov-Vim (https://github.com/nyarly/Simplecov-Vim) and is under the MIT Licence.</p>
<p>The MIT License</p>
<p>Copyright (c) 2011 Judson Lester</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
