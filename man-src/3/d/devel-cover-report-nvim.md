---
title: "Devel::Cover::Report::Nvim(3)"
name: "devel-cover-report-nvim"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-report-nvim/"
description: "Devel::Cover::Report::Nvim – Backend for displaying coverage data in Neovim"
---

<p>Devel::Cover::Report::Nvim – Backend for displaying coverage data in Neovim</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> cover -report nvim</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a reporting mechanism for displaying coverage data in Neovim using Lua. It is designed to be called from the &quot;cover&quot; program.</p>
<p>By default, the output of this report is a file named &quot;coverage.lua&quot; in the directory of the coverage database. To use it, run</p>

<pre> :luafile cover_db/coverage.lua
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
<p>If the coverage for the file being displayed is out of date the function called <b>coverage_old()</b> is called and passed the name of the file. Similarly, for current coverage data file <b>coverage_valid()</b> is called.</p>
<p>Colors and signs can be customized using global vim variables. Set these in your init.lua or init.vim file before loading the coverage script.</p>
<p>Available configuration variables:</p>

<pre> vim.g.devel_cover_fg         -- Foreground color for covered lines (default: &quot;Green&quot;)
 vim.g.devel_cover_error_fg   -- Foreground color for uncovered lines (default: &quot;Red&quot;)
 vim.g.devel_cover_bg         -- Background color for covered lines (default: nil)
 vim.g.devel_cover_error_bg   -- Background color for uncovered lines (default: nil)
 vim.g.devel_cover_valid_bg   -- Background when coverage is current (default: nil)
 vim.g.devel_cover_old_bg     -- Background when coverage is old (default: nil)
 vim.g.devel_cover_cterm      -- Terminal styling (default: &quot;bold&quot;)
 vim.g.devel_cover_gui        -- GUI styling (default: &quot;bold&quot;)
 vim.g.devel_cover_linehl     -- Line highlight group for covered (default: &quot;cov&quot;)
 vim.g.devel_cover_linehl_error -- Line highlight group for errors (default: &quot;err&quot;)
 vim.g.devel_cover_signs      -- Custom sign text table
 vim.g.devel_cover_sign_group -- Sign group name for dedicated column (default: &quot;DevelCover&quot;)
 vim.g.devel_cover_sign_priority -- Sign priority within group (default: 10)
</pre>
<p>Example configuration for solarized theme in init.lua:</p>

<pre> -- Set colors before loading coverage
 vim.g.devel_cover_fg = &quot;#859900&quot;        -- solarized green
 vim.g.devel_cover_error_fg = &quot;#dc322f&quot;  -- solarized red
 vim.g.devel_cover_valid_bg = &quot;#073642&quot;  -- solarized base02
 vim.g.devel_cover_old_bg = &quot;#342a2a&quot;    -- darker red-tinted background
 vim.g.devel_cover_cterm = &quot;NONE&quot;
 vim.g.devel_cover_gui = &quot;NONE&quot;
 -- Custom sign characters (optional)
 -- Note: The same character is used for both covered/uncovered
 -- The difference is shown through fg/bg colors defined above
 vim.g.devel_cover_signs = {
   pod = &quot;P &quot;,
   subroutine = &quot;R &quot;,
   statement = &quot;· &quot;,  -- Subtle dot for statements (most common)
   branch = &quot;B &quot;,
   condition = &quot;C &quot;
 }
 -- Or for a minimal look that relies purely on colors
 vim.g.devel_cover_bg = &quot;#002b36&quot;        -- dark for covered
 vim.g.devel_cover_error_bg = &quot;#2d1616&quot;  -- dark red for uncovered
 vim.g.devel_cover_signs = {
   pod = &quot;  &quot;,
   subroutine = &quot;  &quot;,
   statement = &quot;│ &quot;,  -- Thin vertical bar (unobtrusive)
   branch = &quot;  &quot;,
   condition = &quot;  &quot;
 }
 -- Or use subtle Unicode characters
 vim.g.devel_cover_signs = {
   pod = &quot;¶ &quot;,
   subroutine = &quot;ƒ &quot;,
   statement = &quot;• &quot;,  -- Small bullet (unobtrusive)
   branch = &quot;» &quot;,
   condition = &quot;? &quot;
 }
 -- For a dedicated coverage column (recommended)
 -- This keeps coverage signs separate from other signs like diagnostics
 vim.g.devel_cover_sign_group = &quot;DevelCover&quot;  -- Creates its own column
 -- You can also configure the sign column appearance
 vim.o.signcolumn = &quot;yes:2&quot;  -- Show 2 sign columns (1 for diagnostics, 1 for coverage)
</pre>
<p>Alternative: You can still override via devel-cover.lua in your config directory for more complex customizations</p>
<p>This configuration sets the background colour of the signs to a dark red when the coverage data is out of date.</p>
<p>coverage.lua adds two user commands: :Cov and :Uncov which can be used to toggle the state of coverage signs.</p>
<p>The idea and the lua template is adapted from the Vim version which was shamelessly stolen from Simplecov-Vim. See https://github.com/nyarly/Simplecov-Vim</p> <h2>SEE ALSO</h2>
<pre> Devel::Cover
 Devel::Cover::Report::Vim
 Simplecov-Vim (https://github.com/nyarly/Simplecov-Vim)
</pre> <h2>LICENCE</h2>
<p>Copyright 2012-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
<p>The template is adapted from the Vim version which was copied from Simplecov-Vim (https://github.com/nyarly/Simplecov-Vim) and is under the MIT Licence.</p>
<p>The MIT License</p>
<p>Copyright (c) 2011 Judson Lester</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 491:</dt> 
<dd>Non-ASCII character seen before =encoding in '&quot;·'. Assuming UTF-8</dd>
</dl>
