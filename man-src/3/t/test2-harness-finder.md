---
title: "Test2::Harness::Finder(3)"
name: "test2-harness-finder"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-finder/"
description: "Test2::Harness::Finder – Library that searches for test files"
---

<p>Test2::Harness::Finder – Library that searches for test files</p> <h2>DESCRIPTION</h2>
<p>The finder is responsible for locating test files that should be run. You can subclass the finder and instruct yath to use your subclass.</p> <h2>SYNOPSIS</h2>
<h3>USING A CUSTOM FINDER</h3><p>To use Test2::Harness::Finder::MyFinder:</p><pre><code>    $ yath test --finder MyFinder</code></pre><p>To use Another::Finder</p><pre><code>    $ yath test --finder +Another::Finder</code></pre><p>By default "Test2::Harness::Finder::" is prefixed onto your custom finder, use '+' before the class name or prevent this.</p><h3>SUBCLASSING</h3><pre><code>    use parent 'Test2::Harness::Finder';
    use Test2::Harness::TestFile;
    # Custom finders may provide their own options if desired.
    # This is optional.
    use App::Yath::Options;
    option foo =&gt; (
        ...
    );
    # This is the main method to override.
    sub find_project_files {
        my $self = shift;
        my ($plugins, $settings, $search) = @_;
        return [
            Test2::Harness::TestFile-&gt;new(...),
            Test2::Harness::TestFile-&gt;new(...),
            ...,
        ];
    }</code></pre><h2>METHODS</h2>
<p>These are important state methods, as well as utility methods for use in your subclasses.</p>
<dl> 
<dt>$bool = $finder-&gt;multi_project</dt> 
<dd>True if the &quot;yath projects&quot; command was used.</dd> 
<dt>$arrayref = $finder-&gt;find_files($plugins, $settings)</dt> 
<dd>This is the main method. This method returns an arrayref of Test2::Harness::TestFile instances, each one representing a single test to run. <p>$plugins is a list of plugins, some may be class names, others may be instances.</p> <p>$settings is an Test2::Harness::Settings instance.</p> <p><b>Note:</b> In many cases it is better to override find_project_files() in your subclasses.</p> </dd> 
<dt>$durations = $finder-&gt;duration_data</dt> 
<dd>This will fetch the durations data if any was provided. This is a hashref of relative test paths as keys where the value is the duration of the file (SHORT, MEDIUM or LONG). <p><b>Note:</b> The result is cached, see <b>pull_durations()</b> to refresh the data.</p> </dd> 
<dt>@reasons = $finder-&gt;exclude_file($test)</dt> 
<dd>The input argument should be an Test2::Harness::Test instance. This will return a list of human readible reasons a test file should be excluded. If the file should not be excluded the list will be empty. <p>This is a utility method that verifies the file is not in an exclude list/pattern. The reasons are provided back in case you need to inform the user.</p> </dd> 
<dt>$bool = $finder-&gt;include_file($test)</dt> 
<dd>The input argument should be an Test2::Harness::Test instance. This is a convenience method around exclude_file(), it will return true when exclude_file() returns an empty list.</dd> 
<dt>$arrayref = $finder-&gt;find_multi_project_files($plugins, $settings)</dt> 
 
<dt>$arrayref = $finder-&gt;find_project_files($plugins, $settings, $search)</dt> 
<dd>These do the heavy lifting for &quot;find_files&quot; <p>The default find_files() implementation is this:</p>  <pre>    sub find_files {
        my $self = shift;
        my ($plugins, $settings) = @_;
        return $self-&gt;find_multi_project_files($plugins, $settings) if $self-&gt;multi_project;
        return $self-&gt;find_project_files($plugins, $settings, $self-&gt;search);
    }
    </pre> <p>Each one returns an arrayref of Test2::Harness::TestFile instances.</p> <p>Note that find_multi_project_files() uses find_project_files() internall, once per project directory.</p> <p>$plugins is a list of plugins, some may be class names, others may be instances.</p> <p>$settings is an Test2::Harness::Settings instance.</p> <p>$search is an arrayref of search paths.</p> </dd> 
<dt>$finder-&gt;munge_settings($settings, $options)</dt> 
<dd>A callback that lets you munge settings and options.</dd> 
<dt>$finder-&gt;pull_durations</dt> 
<dd>This will fetch the durations data if ant was provided. This is a hashref of relative test paths as keys where the value is the duration of the file (SHORT, MEDIUM or LONG). <p><b>duration_data()</b> is a cached version of this. This method will refresh the cache for the other.</p> </dd>
</dl> <h3>FROM SETTINGS</h3>
<p>See App::Yath::Options::Finder for up to date documentation on these.</p>
<dl> 
<dt>$finder-&gt;default_search</dt> 
 
<dt>$finder-&gt;default_at_search</dt> 
 
<dt>$finder-&gt;durations</dt> 
 
<dt>$finder-&gt;maybe_durations</dt> 
 
<dt>$finder-&gt;exclude_files</dt> 
 
<dt>$finder-&gt;exclude_patterns</dt> 
 
<dt>$finder-&gt;no_long</dt> 
 
<dt>$finder-&gt;only_long</dt> 
 
<dt>$finder-&gt;search</dt> 
 
<dt>$finder-&gt;extensions</dt> 

</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
