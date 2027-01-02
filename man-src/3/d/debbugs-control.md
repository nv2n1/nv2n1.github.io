---
title: "Debbugs::Control(3)"
name: "debbugs-control"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-control/"
description: "Debbugs::Control – Routines for modifying the state of bugs"
---

<p>Debbugs::Control -- Routines for modifying the state of bugs</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::Control;</code></pre><h2>DESCRIPTION</h2>
<p>This module is an abstraction of a lot of functions which originally were only present in service.in, but as time has gone on needed to be called from elsewhere.</p>
<p>All of the public functions take the following options:</p>
<dl> 
<dt>debug -- scalar reference to which debbuging information is appended</dt> 
 
<dt>transcript -- scalar reference to which transcript information is appended</dt> 
 
<dt>affected_bugs -- hashref which is updated with bugs affected by this function</dt> 

</dl>
<p>Functions which should (probably) append to the .log file take the following options:</p>
<dl> 
<dt>requester -- Email address of the individual who requested the change</dt> 
 
<dt>request_addr -- Address to which the request was sent</dt> 
 
<dt>request_nn -- Name of queue file which caused this request</dt> 
 
<dt>request_msgid -- Message id of message which caused this request</dt> 
 
<dt>location -- Optional location; currently ignored but may be supported in the future for updating archived bugs upon archival</dt> 
 
<dt>message -- The original message which caused the action to be taken</dt> 
 
<dt>append_log -- Whether or not to append information to the log.</dt> 

</dl>
<p><b>append_log</b> (for most functions) is a special option. When set to false, no appending to the log is done at all. When it is not present, the above information is faked, and appended to the log file. When it is true, the above options must be present, and their values are used.</p> <h2>GENERAL FUNCTIONS</h2> <h3>set_blocks</h3>
<pre>     eval {
            set_block(bug          =&gt; $ref,
                      transcript   =&gt; $transcript,
                      ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                      requester    =&gt; $header{from},
                      request_addr =&gt; $controlrequestaddr,
                      message      =&gt; \@log,
                      affected_packages =&gt; \%affected_packages,
                      recipients   =&gt; \%recipients,
                      block        =&gt; [],
                     );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to set blockers of $ref: $@&quot;;
        }
</pre>
<p>Alters the set of bugs that block this bug from being fixed</p>
<p>This requires altering both this bug (and those it's merged with) as well as the bugs that block this bug from being fixed (and those that it's merged with)</p>
<dl> 
<dt>block -- scalar or arrayref of blocking bugs to set, add or remove</dt> 
 
<dt>add -- if true, add blocking bugs</dt> 
 
<dt>remove -- if true, remove blocking bugs</dt> 

</dl> <h3>set_tag</h3>
<pre>     eval {
            set_tag(bug          =&gt; $ref,
                    transcript   =&gt; $transcript,
                    ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                    requester    =&gt; $header{from},
                    request_addr =&gt; $controlrequestaddr,
                    message      =&gt; \@log,
                    affected_packages =&gt; \%affected_packages,
                    recipients   =&gt; \%recipients,
                    tag          =&gt; [],
                    add          =&gt; 1,
                   );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to set tag on $ref: $@&quot;;
        }
</pre>
<p>Sets, adds, or removes the specified tags on a bug</p>
<dl> 
<dt>tag -- scalar or arrayref of tags to set, add or remove</dt> 
 
<dt>add -- if true, add tags</dt> 
 
<dt>remove -- if true, remove tags</dt> 
 
<dt>warn_on_bad_tags -- if true (the default) warn if bad tags are passed.</dt> 

</dl> <h3>set_severity</h3>
<pre>     eval {
            set_severity(bug          =&gt; $ref,
                         transcript   =&gt; $transcript,
                         ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                         requester    =&gt; $header{from},
                         request_addr =&gt; $controlrequestaddr,
                         message      =&gt; \@log,
                         affected_packages =&gt; \%affected_packages,
                         recipients   =&gt; \%recipients,
                         severity     =&gt; 'normal',
                        );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to set the severity of bug $ref: $@&quot;;
        }
</pre>
<p>Sets the severity of a bug. If severity is not passed, is undefined, or has zero length, sets the severity to the default severity.</p> <h3>set_done</h3>
<pre>     eval {
            set_done(bug          =&gt; $ref,
                     transcript   =&gt; $transcript,
                     ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                     requester    =&gt; $header{from},
                     request_addr =&gt; $controlrequestaddr,
                     message      =&gt; \@log,
                     affected_packages =&gt; \%affected_packages,
                     recipients   =&gt; \%recipients,
                    );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to set foo $ref bar: $@&quot;;
        }
</pre>
<p>Foo frobinates</p> <h3>set_submitter</h3>
<pre>     eval {
            set_submitter(bug          =&gt; $ref,
                          transcript   =&gt; $transcript,
                          ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                          requester    =&gt; $header{from},
                          request_addr =&gt; $controlrequestaddr,
                          message      =&gt; \@log,
                          affected_packages =&gt; \%affected_packages,
                          recipients   =&gt; \%recipients,
                          submitter    =&gt; $new_submitter,
                          notify_submitter =&gt; 1,
                          );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to set the forwarded-to-address of $ref: $@&quot;;
        }
</pre>
<p>Sets the submitter of a bug. If notify_submitter is true (the default), notifies the old submitter of a bug on changes</p> <h3>set_forwarded</h3>
<pre>     eval {
            set_forwarded(bug          =&gt; $ref,
                          transcript   =&gt; $transcript,
                          ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                          requester    =&gt; $header{from},
                          request_addr =&gt; $controlrequestaddr,
                          message      =&gt; \@log,
                          affected_packages =&gt; \%affected_packages,
                          recipients   =&gt; \%recipients,
                          forwarded    =&gt; $forward_to,
                          );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to set the forwarded-to-address of $ref: $@&quot;;
        }
</pre>
<p>Sets the location to which a bug is forwarded. Given an undef forwarded, unsets forwarded.</p> <h3>set_title</h3>
<pre>     eval {
            set_title(bug          =&gt; $ref,
                      transcript   =&gt; $transcript,
                      ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                      requester    =&gt; $header{from},
                      request_addr =&gt; $controlrequestaddr,
                      message      =&gt; \@log,
                      affected_packages =&gt; \%affected_packages,
                      recipients   =&gt; \%recipients,
                      title        =&gt; $new_title,
                      );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to set the title of $ref: $@&quot;;
        }
</pre>
<p>Sets the title of a specific bug</p> <h3>set_package</h3>
<pre>     eval {
            set_package(bug          =&gt; $ref,
                        transcript   =&gt; $transcript,
                        ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                        requester    =&gt; $header{from},
                        request_addr =&gt; $controlrequestaddr,
                        message      =&gt; \@log,
                        affected_packages =&gt; \%affected_packages,
                        recipients   =&gt; \%recipients,
                        package      =&gt; $new_package,
                        is_source    =&gt; 0,
                       );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to assign or reassign $ref to a package: $@&quot;;
        }
</pre>
<p>Indicates that a bug is in a particular package. If is_source is true, indicates that the package is a source package. [Internally, this causes src: to be prepended to the package name.]</p>
<p>The default for is_source is 0. As a special case, if the package starts with 'src:', it is assumed to be a source package and is_source is overridden.</p>
<p>The package option must match the package_name_re regex.</p> <h3>set_found</h3>
<pre>     eval {
            set_found(bug          =&gt; $ref,
                      transcript   =&gt; $transcript,
                      ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                      requester    =&gt; $header{from},
                      request_addr =&gt; $controlrequestaddr,
                      message      =&gt; \@log,
                      affected_packages =&gt; \%affected_packages,
                      recipients   =&gt; \%recipients,
                      found        =&gt; [],
                      add          =&gt; 1,
                     );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to set found on $ref: $@&quot;;
        }
</pre>
<p>Sets, adds, or removes the specified found versions of a package</p>
<p>If the version list is empty, and the bug is currently not &quot;done&quot;, causes the done field to be cleared.</p>
<p>If any of the versions added to found are greater than any version in which the bug is fixed (or when the bug is found and there are no fixed versions) the done field is cleared.</p> <h3>set_fixed</h3>
<pre>     eval {
            set_fixed(bug          =&gt; $ref,
                      transcript   =&gt; $transcript,
                      ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                      requester    =&gt; $header{from},
                      request_addr =&gt; $controlrequestaddr,
                      message      =&gt; \@log,
                      affected_packages =&gt; \%affected_packages,
                      recipients   =&gt; \%recipients,
                      fixed        =&gt; [],
                      add          =&gt; 1,
                      reopen       =&gt; 0,
                     );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to set fixed on $ref: $@&quot;;
        }
</pre>
<p>Sets, adds, or removes the specified fixed versions of a package</p>
<p>If the fixed versions are empty (or end up being empty after this call) or the greatest fixed version is less than the greatest found version and the reopen option is true, the bug is reopened.</p>
<p>This function is also called by the reopen function, which causes all of the fixed versions to be cleared.</p> <h3>set_merged</h3>
<pre>     eval {
            set_merged(bug          =&gt; $ref,
                       transcript   =&gt; $transcript,
                       ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                       requester    =&gt; $header{from},
                       request_addr =&gt; $controlrequestaddr,
                       message      =&gt; \@log,
                       affected_packages =&gt; \%affected_packages,
                       recipients   =&gt; \%recipients,
                       merge_with   =&gt; 12345,
                       add          =&gt; 1,
                       force        =&gt; 1,
                       allow_reassign =&gt; 1,
                       reassign_same_source_only =&gt; 1,
                      );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to set merged on $ref: $@&quot;;
        }
</pre>
<p>Sets, adds, or removes the specified merged bugs of a bug</p>
<p>By default, requires</p> <h3>affects</h3>
<pre>     eval {
            affects(bug          =&gt; $ref,
                    transcript   =&gt; $transcript,
                    ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                    requester    =&gt; $header{from},
                    request_addr =&gt; $controlrequestaddr,
                    message      =&gt; \@log,
                    affected_packages =&gt; \%affected_packages,
                    recipients   =&gt; \%recipients,
                    packages     =&gt; undef,
                    add          =&gt; 1,
                    remove       =&gt; 0,
                   );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to mark $ref as affecting $packages: $@&quot;;
        }
</pre>
<p>This marks a bug as affecting packages which the bug is not actually in. This should only be used in cases where fixing the bug instantly resolves the problem in the other packages.</p>
<p>By default, the packages are set to the list of packages passed. However, if you pass add =&gt; 1 or remove =&gt; 1, the list of packages passed are added or removed from the affects list, respectively.</p> <h2>SUMMARY FUNCTIONS</h2> <h3>summary</h3>
<pre>     eval {
            summary(bug          =&gt; $ref,
                    transcript   =&gt; $transcript,
                    ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                    requester    =&gt; $header{from},
                    request_addr =&gt; $controlrequestaddr,
                    message      =&gt; \@log,
                    affected_packages =&gt; \%affected_packages,
                    recipients   =&gt; \%recipients,
                    summary      =&gt; undef,
                   );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to mark $ref with summary foo: $@&quot;;
        }
</pre>
<p>Handles all setting of summary fields</p>
<p>If summary is undef, unsets the summary</p>
<p>If summary is 0 or -1, sets the summary to the first paragraph contained in the message passed.</p>
<p>If summary is a positive integer, sets the summary to the message specified.</p>
<p>Otherwise, sets summary to the value passed.</p> <h2>OUTLOOK FUNCTIONS</h2> <h3>outlook</h3>
<pre>     eval {
            outlook(bug          =&gt; $ref,
                    transcript   =&gt; $transcript,
                    ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                    requester    =&gt; $header{from},
                    request_addr =&gt; $controlrequestaddr,
                    message      =&gt; \@log,
                    affected_packages =&gt; \%affected_packages,
                    recipients   =&gt; \%recipients,
                    outlook      =&gt; undef,
                   );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to mark $ref with outlook foo: $@&quot;;
        }
</pre>
<p>Handles all setting of outlook fields</p>
<p>If outlook is undef, unsets the outlook</p>
<p>If outlook is 0, sets the outlook to the first paragraph contained in the message passed.</p>
<p>If outlook is a positive integer, sets the outlook to the message specified.</p>
<p>Otherwise, sets outlook to the value passed.</p> <h3>clone_bug</h3>
<pre>     eval {
            clone_bug(bug          =&gt; $ref,
                      transcript   =&gt; $transcript,
                      ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                      requester    =&gt; $header{from},
                      request_addr =&gt; $controlrequestaddr,
                      message      =&gt; \@log,
                      affected_packages =&gt; \%affected_packages,
                      recipients   =&gt; \%recipients,
                     );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to clone bug $ref bar: $@&quot;;
        }
</pre>
<p>Clones the given bug.</p>
<p>We currently don't support cloning merged bugs, but this could be handled by internally unmerging, cloning, then remerging the bugs.</p> <h2>OWNER FUNCTIONS</h2> <h3>owner</h3>
<pre>     eval {
            owner(bug          =&gt; $ref,
                  transcript   =&gt; $transcript,
                  ($dl &gt; 0 ? (debug =&gt; $transcript):()),
                  requester    =&gt; $header{from},
                  request_addr =&gt; $controlrequestaddr,
                  message      =&gt; \@log,
                  recipients   =&gt; \%recipients,
                  owner        =&gt; undef,
                 );
        };
        if ($@) {
            $errors++;
            print {$transcript} &quot;Failed to mark $ref as having an owner: $@&quot;;
        }
</pre>
<p>Handles all setting of the owner field; given an owner of undef or of no length, indicates that a bug is not owned by anyone.</p> <h2>ARCHIVE FUNCTIONS</h2> <h3>bug_archive</h3>
<pre>     my $error = '';
     eval {
        bug_archive(bug =&gt; $bug_num,
                    debug =&gt; \$debug,
                    transcript =&gt; \$transcript,
                   );
     };
     if ($@) {
        $errors++;
        transcript(&quot;Unable to archive $bug_num\n&quot;);
        warn $@;
     }
     transcript($transcript);
</pre>
<p>This routine archives a bug</p>
<dl> 
<dt>bug -- bug number</dt> 
 
<dt>check_archiveable -- check wether a bug is archiveable before archiving; defaults to 1</dt> 
 
<dt>archive_unarchived -- whether to archive bugs which have not previously been archived; defaults to 1. [Set to 0 when used from control@]</dt> 
 
<dt>ignore_time -- whether to ignore time constraints when archiving a bug; defaults to 0.</dt> 

</dl> <h3>bug_unarchive</h3>
<pre>     my $error = '';
     eval {
        bug_unarchive(bug =&gt; $bug_num,
                      debug =&gt; \$debug,
                      transcript =&gt; \$transcript,
                     );
     };
     if ($@) {
        $errors++;
        transcript(&quot;Unable to archive bug: $bug_num&quot;);
     }
     transcript($transcript);
</pre>
<p>This routine unarchives a bug</p> <h3>valid_usertag</h3>
<pre>     valid_usertag
</pre>
<p>This checks if the usertag contains valid characters or not.</p> <h3>append_action_to_log</h3>
<pre>     append_action_to_log
</pre>
<p>This should probably be moved to Debbugs::Log; have to think that out some more.</p> <h2>PRIVATE FUNCTIONS</h2> <h3>__handle_affected_packages</h3>
<pre>     __handle_affected_packages(affected_packages =&gt; {},
                                data =&gt; [@data],
                               )
</pre> <h3>__handle_debug_transcript</h3>
<pre>     my ($debug,$transcript) = __handle_debug_transcript(%param);
</pre>
<p>Returns a debug and transcript filehandle</p> <h3>__bug_info</h3>
<pre>     __bug_info($data)
</pre>
<p>Produces a small bit of bug information to kick out to the transcript</p> <h3>__internal_request</h3>
<pre>     __internal_request()
     __internal_request($level)
</pre>
<p>Returns true if the caller of the function calling __internal_request belongs to __PACKAGE__</p>
<p>This allows us to be magical, and don't bother to print bug info if the second caller is from this package, amongst other things.</p>
<p>An optional level is allowed, which increments the number of levels to check by the given value. [This is basically for use by internal functions like __begin_control which are always called by &quot;__PACKAGE__&quot;.</p> <h3>__begin_control</h3>
<pre>     my %info = __begin_control(%param,
                                archived=&gt;1,
                                command=&gt;'unarchive');
     my ($debug,$transcript) = @info{qw(debug transcript)};
     my @data = @{$info{data}};
     my @bugs = @{$info{bugs}};
</pre>
<p>Starts the process of modifying a bug; handles all of the generic things that almost every control request needs</p>
<p>Returns a hash containing</p>
<dl> 
<dt>new_locks -- number of new locks taken out by this call</dt> 
 
<dt>debug -- the debug file handle</dt> 
 
<dt>transcript -- the transcript file handle</dt> 
 
<dt>data -- an arrayref containing the data of the bugs corresponding to this request</dt> 
 
<dt>bugs -- an arrayref containing the bug numbers of the bugs corresponding to this request</dt> 

</dl> <h3>__end_control</h3>
<pre>     __end_control(%info);
</pre>
<p>Handles tearing down from a control request</p> <h3>check_limit</h3>
<pre>     check_limit(data =&gt; \@data, limit =&gt; $param{limit});
</pre>
<p>Checks to make sure that bugs match any limits; each entry of @data much satisfy the limit.</p>
<p>Returns true if there are no entries in data, or there are no keys in limit; returns false (0) if there are any entries which do not match.</p>
<p>The limit hashref elements can contain an arrayref of scalars to match; regexes are also acccepted. At least one of the entries in each element needs to match the corresponding field in all data for the limit to succeed.</p> <h3>die</h3>
<pre>     sig_die &quot;foo&quot;
</pre>
<p>We override die to specially handle unlocking files in the cases where we are called via eval. [If we're not called via eval, it doesn't matter.]</p>
