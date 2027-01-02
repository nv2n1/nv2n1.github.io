---
title: "Dancer2::Manual(3)"
name: "dancer2-manual"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-manual/"
description: "Dancer2::Manual – A guide to building web applications with Dancer2"
---

<p>Dancer2::Manual – A guide to building web applications with Dancer2</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>Introduction to Dancer2: Managing Danceyland</h2>
<p>Welcome to Danceyland! As the new manager of this amazing park, you'll be maintaining and enhancing the experience for all your visitors. Imagine each attraction, food stall, and ticket booth as different locations in your web application. Let's explore how to manage these various components using Dancer2.</p>
<p>If you're not sure if you're at the correct spot in the park, the documentation map can help you find your way.</p> <h3>What is Dancer2?</h3>
<p>Dancer2 is a free and open-source web application framework written in Perl. It’s a complete rewrite of the original Dancer, designed to be powerful and flexible, yet incredibly easy to use.</p>
<p>With Dancer2, getting your web app up and running is a breeze. It boasts a rich ecosystem of adapters for popular template engines, session storage solutions, logging methods, serializers, and plugins. This means you can build your app your way, effortlessly. In this guide, we'll leverage those strengths to build and manage Danceyland.</p>
<p>Before we learn the ins and outs of managing your park, make sure you head over to the quick start guide and get your development machine set up with Dancer2. Once it's installed, make sure to build your park:</p>

<pre>    dancer2 gen -a Danceyland
</pre> <h2>Routes: Different Attractions and Facilities</h2>
<p>Core to Dancer2 is the concept of routes. Each attraction in your theme park is like a route in your web application. Visitors (users) can navigate to different attractions, just as they would visit different routes in your app.</p>
<p>Let's show some of the rides and facilities in our park:</p>

<pre>    # Defining routes for our theme park
    get '/' =&gt; sub {
        return &quot;Welcome to Danceyland!&quot;;
    };
    get '/roller-coaster' =&gt; sub {
        return &quot;Enjoy the thrilling roller coaster ride!&quot;;
    };
    post '/buy-ticket' =&gt; sub {
        my $ticket = body_parameters-&gt;get('ticket');
        # Do something with ticket data
        return &quot;You bought a $ticket ticket!&quot;;
    };
</pre>
<dl> 
<dt>The `/` route is like the main entrance to our theme park. Visitors are greeted with a welcome message.</dt> 
 
<dt>The `/roller-coaster` route is a thrilling ride. When visitors take this path, they get a special message.</dt> 
 
<dt>The `/buy-ticket` route is the ticket booth. Visitors buy their tickets here.</dt> 

</dl> <h3>New Keywords</h3>
<dl> 
<dt>get</dt> 
<dd>This keyword defines a route that responds to HTTP GET requests. It takes two parameters: the route path and a subroutine that defines the response.  <pre>    get '/path' =&gt; sub {
        return &quot;Response text&quot;;
    };
    </pre> <p>Note that a route to match &quot;HEAD&quot; requests is automatically created when you create a &quot;GET&quot; route.</p> </dd> 
<dt>post</dt> 
<dd>This keyword defines a route that responds to HTTP POST requests. It works similarly to &quot;get&quot;, but is used for actions like submitting forms or buying tickets.  <pre>    post '/path' =&gt; sub {
        my $param = body_parameters-&gt;get('param');
        return &quot;You submitted: $param&quot;;
    };
    </pre> </dd>
</dl>
<p>So exactly what are these HTTP requests, and what are they all about?</p> <h3>HTTP Methods: Visitor Actions</h3>
<p>Think of HTTP methods as the different actions visitors can take in your theme park. Entering the park, buying tickets, updating ticket details, and leaving the park are all actions represented by &quot;GET&quot;, &quot;POST&quot;, &quot;PUT&quot;, &quot;DEL&quot;, &quot;OPTIONS&quot;, and &quot;PATCH&quot; methods respectively.</p>
<p>Handling visitor actions in the park:</p>

<pre>    # Defining HTTP methods for visitor actions
    get '/' =&gt; sub {
        return &quot;Welcome to Danceyland!&quot;;
    };
    post '/buy-ticket' =&gt; sub {
        my $ticket = body_parameters-&gt;get('ticket');
        return &quot;You bought a $ticket ticket!&quot;;
    };
    put '/update-ticket' =&gt; sub {
        my $new_ticket = body_parameters-&gt;get('new_ticket');
        return &quot;Your ticket has been updated to $new_ticket!&quot;;
    };
    del '/leave-park' =&gt; sub {
        return &quot;Thank you for visiting! Please come again!&quot;;
    };
    options '/park/info' =&gt; sub {
        return &quot;Allowed methods: GET, POST, PUT&quot;;
    };
    patch '/profile/:id' =&gt; sub {
        my $user_id = route_parameters-&gt;get('id');
        my $new_email = body_parameters-&gt;get('email');
        return &quot;Updated profile for user $user_id with email $new_email&quot;;
    };
</pre>
<dl> 
<dt>GET: Visitors enter the park and see a welcome message.</dt> 
 
<dt>POST: Visitors buy a ticket.</dt> 
 
<dt>PUT: Visitors update their ticket details.</dt> 
 
<dt>DELETE: Visitors leave the park.</dt> 
 
<dt>PATCH: Update part of a visitor's profile (in this case, email).</dt> 
 
<dt>OPTIONS: Describing the available operations on a specific route.</dt> 
<dd>Keep in mind, you would rarely implement this in your web application.</dd>
</dl>
<p>These are good conventions to follow, but you can make your route handlers do whatever makes the most sense for your application.</p> <h3>Routes, Route Definitions, and Route Handlers</h3>
<p>You may hear other Dancer developers talk about &quot;routes&quot;, &quot;route definitions&quot;, and &quot;route handlers&quot;. &quot;Route definitions&quot; refers to the HTTP method and URL to respond to, while &quot;route handler&quot; is only the code implementing functionality for that definition. The two of these together make what's known as a route.</p>

<pre>    get '/' =&gt; sub {...};
</pre>
<dl> 
<dt>The verb, path, and subroutine is a route definition (AKA &quot;route&quot;).</dt> 
 
<dt>Only the subroutine reference (&quot;sub {...}&quot;) is the route handler.</dt> 
 
<dt>The route definition <i>and</i> the route handler collectively are the route.</dt> 

</dl>
<p>Each route requires a defintion and handler. The route needs to either return a string or Perl data structure to be rendered for the client. We'll learn more about rendering data structures later in our guide to Danceyland; for now, we're going to focus on returning strings, which will be rendered as HTML.</p>
<p><i>What if we want a single park location to respond to multiple request types?</i></p>
<p>Route definitions can use &quot;any&quot; to match all, or a specified list of HTTP methods.</p>
<p>The following will match any HTTP request to the path &quot;/visitor-center&quot;:</p>

<pre>    any '/visitor-center' =&gt; sub {
        # Write code to do something at the visitor center!
    }
</pre>
<p>The following will match GET or POST requests to &quot;/visitor-center&quot;:</p>

<pre>    any ['get', 'post'] =&gt; '/visitor-center' =&gt; sub {
        # Write code to do something at the visitor center!
    };
</pre> <h3>URI Generation</h3>
<p>Dancer2 can generate URIs using the &quot;uri_for&quot; and &quot;uri_for_route&quot; keywords. Letting Dancer2 generate URIs helps ensure consistency, and reduces the amount of maintenance needed by making sure URIs are always up to date as the application evolves over time.</p>
<p><i>uri_for</i></p>
<p>The &quot;uri_for&quot; keyword is used to generate a URI for a given path within your application, including query parameters. It's especially useful when you want to construct URLs dynamically inside your routes.</p>
<p>Example: Generating a URI in Danceyland</p>

<pre>    get '/ride/:name' =&gt; sub {
        my $ride_name = route_parameters-&gt;get('name');
        return 'Enjoy the ride at ' . uri_for(&quot;/ride/$ride_name&quot;);
    };
</pre>
<p>In this example, &quot;uri_for&quot; generates a full URI for the ride name in Danceyland.</p>
<p><i>uri_for_route</i></p>
<p>The &quot;uri_for_route&quot; keyword creates a URL for a named route. In Danceyland, it can be used to generate a URL to any part of the park that has a named route.</p>
<p>For more information, see &quot;uri_for_route&quot; in Dancer2::Manual::Keywords.</p>
<p><i>Example 1: Basic Usage</i></p>

<pre>    get 'films' =&gt; '/cinemaland/film-gallery' =&gt; sub {
        return &quot;See the films at &quot; . uri_for_route('films');
    };
</pre>
<p>In this example, the route is named &quot;animals&quot;, and &quot;uri_for_route&quot; generates a URL pointing to it.</p>
<p><i>Example 2: Using Route Parameters</i></p>

<pre>    get 'ride' =&gt; '/ride/:name' =&gt; sub {
        my $ride_name = route_parameters-&gt;get('name');
        return &quot;Ride details: &quot; . uri_for_route('ride', { name =&gt; $ride_name });
    };
</pre>
<p>This example uses &quot;uri_for_route&quot; to generate a URL that includes the named route parameter &quot;name&quot;.</p>
<p><i>Example 3: Including Query Parameters</i></p>

<pre>    get 'search' =&gt; '/search' =&gt; sub {
        return uri_for_route('search', { q =&gt; 'roller coaster' });
    };
    get '/search' =&gt; sub {
        my $query = query_parameters-&gt;get('q');
        return &quot;Search results for: $query&quot;;
    };
</pre>
<p>In this example, &quot;uri_for_route&quot; generates a URL for the named route &quot;search&quot; with the query parameter &quot;q&quot; set to &quot;roller coaster&quot;.</p> <h3>Parameter Handling</h3>
<p>In Danceyland, visitors will often need to communicate with park staff. Similarly, your apps will need to take in information from application users via parameters. Dancer2 provides several methods for handling different types of parameters.</p>
<p><i>Keywords for working with parameters</i></p>
<p>param and params (Not Recommended)</p>
<p>The &quot;param&quot; and &quot;params&quot; keywords are legacy methods to access request parameters. While still functional, they are not recommended for new applications. Instead, you should use the more specific keywords like &quot;route_parameters&quot;, &quot;query_parameters&quot;, and &quot;body_parameters&quot; for clarity and precision.</p>
<p>Example: Using param (Not Recommended)</p>

<pre>    get '/submit' =&gt; sub {
        # Please use query_parameters() shown below
        my $name = param('name');
        return &quot;Submitted name: $name&quot;;
    };
</pre>
<p>Example: Using params (Not Recommended)</p>

<pre>    get '/all-params' =&gt; sub {
        # Pleaase use query_parameters() shown below
        my %all_params = params;
        return &quot;All parameters: &quot; . join(', ', %all_params);
    };
</pre>
<p>&quot;param&quot; and &quot;params&quot; are included here for completeness but are not the preferred methods for handling parameters in Danceyland.</p>
<p>body_parameters</p>
<p>This keyword retrieves parameters from the body of the request, typically used in POST requests.</p>
<p>Example of &quot;body_parameters&quot; with multiple values:</p>

<pre>    post '/submit' =&gt; sub {
        my $name  = body_parameters-&gt;get('name');
        my $email = body_parameters-&gt;get('email');
        return &quot;Submitted name: $name, email: $email&quot;;
    };
</pre>
<p>query_parameters</p>
<p>This keyword retrieves parameters from the query string of the request URL:</p>

<pre>    # Matches URL: /search?q=rides&amp;cat=thrill
    get '/search' =&gt; sub {
        my $query    = query_parameters-&gt;get('q');
        my $category = query_parameters-&gt;get('cat');
        return &quot;Search query: $query in category: $category&quot;;
    };
</pre>
<p>The above route would match the URL &quot;/search?q=rides&amp;cat=thrill&quot;.</p>
<p>route_parameters</p>
<p>This keyword retrieves named parameters from the route declaration:</p>

<pre>    # Matches URL: /user/123
    get '/user/:id' =&gt; sub {
        my $user_id = route_parameters-&gt;get('id');
        return &quot;User ID: $user_id&quot;;
    };
</pre>
<p>get_all</p>
<p>This method works for all of the above parameter-fetching keywords. If you have a parameter that may contain more than one value, &quot;get_all&quot; will return an array reference containing all selected values, even if there is only a single value returned.</p>
<p>Example of &quot;get_all&quot;:</p>

<pre>    # Matches URL: /all-params?name=John&amp;age=30
    get '/all-params' =&gt; sub {
        my $params = query_parameters-&gt;get_all();
        return &quot;All query parameters: &quot; . join(', ', %$params);
    };
</pre>
<p><i>Named Route Parameters</i></p>
<p>Named route parameters allow you to capture specific segments of the URL and use them in your route handler:</p>

<pre>    # Matches URL: /ride/roller-coaster
    get '/ride/:name' =&gt; sub {
        my $ride_name = route_parameters-&gt;get('name');
        return &quot;Welcome to the $ride_name ride!&quot;;
    };
</pre>
<p>Named route parameters are retrieved with the &quot;route_parameters&quot; keyword.</p>
<p><i>Wildcard Route Parameters</i></p>
<p>Wildcard route parameters allow you to capture arbitrary parts of the URL. There are two types: &quot;splat&quot; and &quot;megasplat&quot;. &quot;splat&quot; is represented by a single asterisk (&quot;*&quot;), and megaspat is represented by a double asterisk (&quot;**&quot;).</p>
<p>Examples of wildcard route parameters include:</p>
<dl> 
<dt>splat: Captures one segment of the URL</dt> 
<dd> <pre>    # Matches URL: /files/document.txt
    get '/files/*' =&gt; sub {
        my ($file) = splat;
        return &quot;You requested the file: $file&quot;;
    };
    </pre> </dd> 
<dt>megasplat: Captures multiple segments of the URL</dt> 
<dd> <pre>    # Matches URL: /files/documents/reports/2023/summary.txt
    get '/files/**' =&gt; sub {
        my @files = splat;
        return &quot;You requested the files: &quot; . join(', ', @files);
    };
    </pre> </dd>
</dl>
<p><i>Combining named and wildcard parameters</i></p>
<p>You can combine named and wildcard parameters in your routes to capture both specific and arbitrary segments of the URL.</p>
<p>Example combining named and wildcard parameters:</p>

<pre>    # Matches URL: /user/123/files/documents/reports/2023/summary.txt
    get '/user/:id/files/**' =&gt; sub {
        my $user_id = route_parameters-&gt;get('id');
        my @files = splat;
        return &quot;User ID: $user_id requested the files: &quot; . join(', ', @files);
    };
</pre>
<p><i>Named parameters with type constraints</i></p>
<p>Type constraints allow you to enforce specific types for named parameters, ensuring that the parameters meet certain criteria.</p>
<p>Dancer2 natively supports named parameters with type constraints without needing to rely on external plugins. Here’s how to declare and use type constraints for named route parameters in Dancer2:</p>

<pre>    use Dancer2;
    get '/ride/:id[Int]' =&gt; sub {
        my $id = route_parameters-&gt;get('id');
        return &quot;Ride ID: $id&quot;;
    };
    get '/guest/:name[Str]' =&gt; sub {
        my $name = route_parameters-&gt;get('name');
        return &quot;Guest Name: $name&quot;;
    };
    MyApp-&gt;to_app();
</pre>
<ul> <li><b>Int</b>: This constraint ensures that the &quot;id&quot; parameter must be an integer.</li> <li><b>Str</b>: This ensures that the &quot;name&quot; parameter must be a string.</li>
</ul>
<p>Note: For more complex parameter types, the &quot;Dancer2::Plugin::ParamTypes&quot; module provides additional constraints and validation for all parameter types.</p>
<p><i>Wildcard Parameters with Type Constraints</i></p>
<p>You can also enforce type constraints on wildcard parameters:</p>

<pre>    # Matches URL: /images/photo.jpg
    get '/images/*.*[ArrayRef[Str]]' =&gt; sub {
        my ($filename, $extension) = splat;
        return &quot;Filename: $filename, Extension: $extension&quot;;
    };
    # Matches URL: /documents/folder/subfolder/file.txt
    get '/documents/**[ArrayRef[Str]]' =&gt; sub {
        my @path = splat;
        return &quot;Document path: &quot; . join('/', @path);
    };
</pre>
<p><i>Regex Route Matching</i></p>
<p>Regex route matching allows you to define routes using regular expressions, providing more flexibility in matching URLs:</p>

<pre>    # Matches URL: /product/12345
    get qr{/product/(\d+)} =&gt; sub {
        my ($product_id) = splat;
        return &quot;Product ID: $product_id&quot;;
    };
    # Matches URL: /category/electronics
    get qr{/category/(\w+)} =&gt; sub {
        my ($category_name) = splat;
        return &quot;Category: $category_name&quot;;
    };
</pre>
<p>It is also possible to use named captures in regular expressions:</p>

<pre>    # Matches URL: /product/12345
    get qr{/product/(?&lt;product_id&gt;\d+)} =&gt; sub {
        my $product_id = captures-&gt;{'product_id'};
        return &quot;Product ID: $product_id&quot;;
    };
</pre>
<p><i>Combining Examples</i></p>

<pre>    # Matches URL: /item/42/specifications
    get '/item/:id[Int]/*[ArrayRef[Str]]' =&gt; sub {
        my $item_id = route_parameters-&gt;get('id');
        my ($detail) = splat;
        return &quot;Item ID: $item_id, Detail: $detail&quot;;
    };
    # Matches URL: /archive/2023/07/10
    get qr{/archive/(\d{4})/(\d{2})/(\d{2})} =&gt; sub {
        my ($year, $month, $day) = splat;
        return &quot;Archive for: $year-$month-$day&quot;;
    };
</pre> <h3>Organizing routes and growing your app using prefix</h3>
<p>The prefix DSL keyword helps you group related routes. For example, you can organize all the routes of a given section in Danceyland with the &quot;prefix&quot; keyword as such:</p>

<pre>    package MyApp;
    use Dancer2;
    # Prefix for Cinemaland
    prefix '/cinemaland' =&gt; sub {
        get '/film-gallery' =&gt; sub {
            return &quot;Welcome to Cinemaland! Here you can learn about famous movies.&quot;;
        };
        get '/movie-schedule' =&gt; sub {
            return &quot;Movie Schedule: 10 AM and 4 PM.&quot;;
        };
    };
    # Prefix for Actionland
    prefix '/actionland' =&gt; sub {
        get '/thrill-rides' =&gt; sub {
            return &quot;Welcome to Actionland! Enjoy the thrill rides.&quot;;
        };
        get '/roller-coaster' =&gt; sub {
            return &quot;The best roller coaster in the park!&quot;;
        };
    };
    MyApp-&gt;to_app();
</pre>
<p>This example organizes routes by grouping all cinema-related activities under &quot;/cinemaland&quot; and all rides under &quot;/actionland&quot;.</p> <h3>Controlling the flow with forward, redirect, and pass</h3>
<p>These DSL keywords in Dancer2 allow you to manage the flow of actions within your routes. Here’s how they work in Danceyland.</p>
<p><i>forward</i></p>
<p>&quot;forward&quot; allows you to forward the current request to another route handler, as if it were redirected, but without sending a new HTTP request. Put another way, a different route than the one requested is processed, but the address in the user's browser's bar stays the same.</p>
<p>Example</p>

<pre>    get '/guest-services' =&gt; sub {
        forward '/info';  # Forwards to /info
    };
    get '/info' =&gt; sub {
        return &quot;Welcome to Guest Services. How can we help you today?&quot;;
    };
</pre>
<p>In this example, when a visitor goes to &quot;/guest-services&quot;, they are forwarded to the &quot;/info&quot; route internally, however, the vistor's browser still shows they are in &quot;/guest-services&quot;.</p>
<p><i>redirect</i></p>
<p>&quot;redirect&quot; sends an HTTP redirect to the client, instructing their browser to make a new request to a different URL. At the end of the request, the user's browser will show a different URL than the one they originally navigated to.</p>
<p>Example</p>

<pre>    get '/old-roller-coaster' =&gt; sub {
        redirect '/new-roller-coaster';
    };
    get '/new-roller-coaster' =&gt; sub {
        return &quot;Welcome to the new and improved roller coaster!&quot;;
    };
</pre>
<p>When a visitor requests &quot;/old-roller-coaster&quot;, they are redirected to &quot;/new-roller-coaster&quot;. The browser's URL will now show &quot;/new-roller-coaster&quot;.</p>
<p><i>pass</i></p>
<p>&quot;pass&quot; tells Dancer2 to skip the current route and continue looking for the next matching route.</p>
<p>Example</p>

<pre>    get '/vip-area' =&gt; sub {
        if (!session('is_vip')) {
            pass;  # Skip to the next matching route if the user is not VIP
        }
        return &quot;Welcome to the VIP area!&quot;;
    };
    get '/vip-area' =&gt; sub {
        return &quot;Access Denied. This area is for VIPs only.&quot;;
    };
</pre>
<p>In this example, if the session doesn’t indicate the user is a VIP, the request will skip to the next matching route, which denies access.</p> <h2>Templates: Displaying Information, and More!</h2>
<p>Templates in a web application help present information in a structured and visually appealing way, much like maps, schedules, and banners in a theme park.</p> <h3>Why do we use templates?</h3>
<p>Templates help separate your display logic from your programming logic. The same code that sends JSON to satisfy an API quest could also be used to display an HTML page containing park information to a user. If the code needed to display HTML is intertwined with the code to gather the data needed, the code necessary to just produce JSON becomes unnecessarily complicated. Templates take the HTML out of your Perl code.</p> <h3>Views</h3>
<p>In Dancer2, &quot;views&quot; refer to the template files that define the structure of the content presented to the users. Views are typically HTML files with embedded placeholders that are dynamically filled with data when rendered.</p>
<p><i>How Views Work</i></p>
<p>Suppose you have a template file called &quot;views/ride.tt&quot;:</p>

<pre>    &lt;h1&gt;&lt;% ride_name %&gt; Ride&lt;/h1&gt;
    &lt;p&gt;Enjoy the thrilling &lt;% ride_name %&gt; ride at Danceyland!&lt;/p&gt;
</pre>
<p>You can use this view in your route handler:</p>

<pre>    get '/ride/:name' =&gt; sub {
        my $ride_name = route_parameters-&gt;get('name');
        template 'ride' =&gt; { ride_name =&gt; $ride_name };
    };
</pre>
<p><i>Example: Displaying a welcome message on a pretty banner</i></p>

<pre>    get '/' =&gt; sub {
        template 'welcome', { message =&gt; &quot;Welcome to Danceyland!&quot; };
    };
</pre>
<p>In this example, the &quot;/&quot; route uses a template to display a welcome message.</p>
<p><i>Example: Displaying the park map</i></p>

<pre>    get '/map' =&gt; sub {
        template 'map', { attractions =&gt; \@attractions };
    };
</pre>
<p><i>Example: Using templates to display various information</i></p>

<pre>    get '/info' =&gt; sub {
        template 'info', {
            title   =&gt; &quot;Park Information&quot;,
            content =&gt; &quot;Here you can find all the information about Danceyland.&quot;,
            hours   =&gt; &quot;Open from 10 AM to 8 PM&quot;,
            contact =&gt; &quot;Call us at 123-456-7890&quot;,
        };
    };
</pre>
<ul> <li>The &quot;/&quot; route uses a template to display a welcome message.</li> <li>The &quot;/map&quot; route uses a template to display the park's map.</li> <li>The &quot;/info&quot; route uses a template to display various pieces of information about the park.</li>
</ul> <h3>New Keywords</h3>
<p><i>template</i></p>
<p>The &quot;template&quot; keyword renders a template file with the provided data. It takes two parameters: the template name and a hash reference of the data to pass to the template.</p>

<pre>    template 'template_name', { key1 =&gt; 'value1', key2 =&gt; 'value2' };
</pre> <h3>Layouts</h3>
<p>Layouts in Dancer2 allow you to wrap views with a common structure, such as a header, footer, or navigation bar, that remains consistent across Danceyland. A layout is just another template that wraps around your page content; it allows you to maintain a consistent look and feel across multiple pages while rendering the dynamic content of each page within the layout.</p>
<p><i>Example: Implementing Layouts in Danceyland</i></p>
<p>Consider Danceyland having a consistent navigation bar across all sections of the site. You can use a layout for this.</p>

<pre>    # views/layouts/main.tt
    &lt;!DOCTYPE html&gt;
    &lt;html lang=&quot;en&quot;&gt;
    &lt;head&gt;
        &lt;meta charset=&quot;UTF-8&quot;&gt;
        &lt;title&gt;Danceyland&lt;/title&gt;
    &lt;/head&gt;
    &lt;body&gt;
        &lt;header&gt;
            &lt;h1&gt;Welcome to Danceyland&lt;/h1&gt;
            &lt;nav&gt;
                &lt;a href=&quot;/&quot;&gt;Home&lt;/a&gt;
                &lt;a href=&quot;/cinemaland/film-gallery&quot;&gt;Cinemaland&lt;/a&gt;
                &lt;a href=&quot;/actionland/thrill-rides&quot;&gt;Actionland&lt;/a&gt;
            &lt;/nav&gt;
        &lt;/header&gt;
        &lt;section&gt;
            &lt;% content %&gt;  &lt;!-- This is where the view content gets inserted --&gt;
        &lt;/section&gt;
        &lt;footer&gt;
            &lt;p&gt;© 2024 Danceyland&lt;/p&gt;
        &lt;/footer&gt;
    &lt;/body&gt;
    &lt;/html&gt;
</pre>
<p>&quot;content&quot; is a special variable for layouts; it is replaced by the output from the &quot;template&quot; keyword.</p>
<p>Route Implementation Using the Layout</p>
<p>If you have a separate layouts for park employees and park guests, you can explicitly choose which layout should be used to wrap page content:</p>

<pre>    get '/food-court/burger-stand' =&gt; sub {
        template items =&gt; {
            foods =&gt; \@foods,
            drinks =&gt; \@drinks,
        }, { layout =&gt; 'main' };
    };
    get '/cinemaland/change-film-reels' =&gt; sub {
        template films =&gt; { films =&gt; \@films }, { layout =&gt; 'employee' };
    };
    get '/actionland/thrill-rides' =&gt; sub {
        template rides =&gt; { rides =&gt; \@rides }, { layout =&gt; 'visitor' };
    };
</pre>
<p>In this example:</p>
<ul> <li>Employees and guests both choose from the same menu, so in the food court, they should be presented with the same standard page elements and options.</li> <li>Guests of Cinemaland aren't required to change the film reels between showings, but park employees are. By specifying a layout of &quot;employee.tt&quot;, they will get a special look and set of options appropriate to park workers. The route renders a template (&quot;films.tt&quot;) within that layout.</li> <li>Park visitors interact with rides differently than employees. By displaying the &quot;rides.tt&quot; template within the &quot;visitor.tt&quot; layout, we can help guests board and get off rides with consistent messaging and instructions.</li>
</ul>
<p>This helps maintain consistency across different pages in Danceyland by reusing the layout and changing only the dynamic content for each route.</p>
<p><i>Default Layout</i></p>
<p>When no layout is explicitly specified in a route, Dancer2 will use the &quot;main&quot; layout as the default:</p>

<pre>    get '/home' =&gt; sub {
        template 'homepage';
    };
</pre>
<p>In this case, Dancer2 renders &quot;homepage.tt&quot; within the default layout &quot;main.tt&quot;.</p>
<p><i>Disabling Layouts</i></p>
<p>If you want to render a view without a layout, you can pass &quot;{ layout =&gt; undef }&quot; to the &quot;template&quot; keyword:</p>

<pre>    get '/payment-options' =&gt; sub {
        template 'payment-options', { }, { layout =&gt; undef };
    };
</pre>
<p>This route renders the &quot;payment-options.tt&quot; template without using the default or any specified layout.</p>
<p>When should I use a layout, and when shouldn't I?</p>
<p>There are three different ways to return data from a Dancer2 app:</p>
<ul> <li>Returning HTML content that represents the entire content of the page (and allowing the browser to render it)</li> <li>HTML content for only a portion of the page (using JS to insert that HTML dynamically in the page, and the browser then takes over rendering it)</li> <li>JSON/XML/etc. content that the JS decides what to do with, possibly rendering some front-end template and updating the DOM nodes</li>
</ul>
<p>For option 1, you would use a layout to ensure a full HTML page is returned. For option 2, you would disable the layout. In option 3, you would serialize a data structure returned from a route.</p>
<p>The benefit of returning a part of a HTML page (option 2) is when:</p>
<ul> <li>You don't want to render the entire page in the backend</li> <li>You don't want to fetch all the data for the entire page (imagine menus, headers, etc.)</li> <li>You prefer to inject the HTML directly to an element, reducing front-end complexity</li>
</ul>
<p>If you are building interfaces with toolkits like htmx &lt;https://htmx.org/&gt; or Turbo &lt;https://turbo.hotwired.dev/&gt;, it's important to only return a partial page.</p> <h3>Default template variables</h3>
<dl> 
<dt>perl_version</dt> 
<dd>The version of Perl that's running Danceyland. This aligns with Perl's special $^V variable.</dd> 
<dt>dancer_version</dt> 
<dd>The current version of Dancer2. Similar to &quot;Dancer2-&gt;VERSION&quot;.</dd> 
<dt>settings</dt> 
<dd>This is a hash containing the configuration of Danceyland.</dd> 
<dt>request</dt> 
<dd>This represents the user's current request. Calling &quot;request&quot; returns a Dancer2::Core::Request object.</dd> 
<dt>params</dt> 
<dd>&quot;params&quot; provides a hash reference of all parameters passed to Danceyland.</dd> 
<dt>vars</dt> 
<dd>This is the list of variables for this request. It is the same thing you would get if you used the &quot;vars&quot; keyword in the application itself. We'll learn more about &quot;vars&quot; in the &quot;Configuration&quot; section.</dd> 
<dt>session</dt> 
<dd>This variable contains all information in the user's session, should one exist. We'll talk more about sessions in the next section.</dd>
</dl> <h3>Configuring the Template Engine</h3>
<p>You can configure the template engine in Dancer2 to customize aspects such as the open and closing tags used for placeholders.</p>
<p><i>Changing Open and Closing Tags</i></p>
<p>In your configuration file (e.g., &quot;config.yml&quot;), you can set the &quot;start_tag&quot; and &quot;stop_tag&quot; options:</p>

<pre>    template: &quot;template_toolkit&quot;
    engines:
      template:
        template_toolkit:
          start_tag: '[%'
          stop_tag: '%]'
</pre>
<p>Dancer2 defaults placeholder tags to &quot;&lt;% %&gt;&quot;. The above configuration restores the Template toolkit defaults of &quot;[% %]&quot;. Your template variables will now look like this:</p>

<pre>    &lt;h1&gt;[% title %]&lt;/h1&gt;
    &lt;p&gt;Welcome to Danceyland!&lt;/p&gt;
</pre>
<p>Most template engines support this functionality, but some (such as Dancer2::Template::Tiny) do not.</p> <h3>Encoding in Templates</h3>
<p>Dancer2 supports encoding for templates to ensure that the content is correctly displayed, especially when dealing with non-ASCII characters:</p>

<pre>    template: &quot;template_toolkit&quot;
    engines:
      template:
        template_toolkit:
          encoding: 'utf-8'
</pre>
<p>This configuration ensures that the templates are processed using UTF-8 encoding. This is particularly important if your templates contain special characters, such as international text or symbols.</p>
<p><i>New Keywords</i></p>
<dl> 
<dt>•</dt> 
<dd>engine <p>At the heart of every attraction in Danceyland lies a powerful engine that brings it to life. Similarly, in Dancer2, the &quot;engine&quot; keyword provides access to the current engine object, whether it's the template engine rendering the views or the logger keeping track of events:</p>  <pre>    my $template_engine = engine 'template';
    </pre> </dd>
</dl> <h3>Comparison of Supported Template Engines</h3>
<p>Dancer2 supports various template engines to give you flexibility in how you render views. Here's a brief comparison of the available engines:</p>
<dl> 
<dt>Dancer2::Template::TemplateToolkit (Template Toolkit, TT)</dt> 
<dd>A powerful and flexible templating system with extensive features like loops, conditions, macros, and plugins. Suitable for complex templating needs.</dd> 
<dt>Dancer2::Template::Mason (Mason)</dt> 
<dd>A component-based templating system that allows embedding Perl code within templates. Ideal for complex web applications that require reusable components.</dd> 
<dt>Dancer2::Template::Xslate (Xslate)</dt> 
<dd>A high-performance templating engine that offers a mix of syntax styles. Great for applications requiring speed and flexibility.</dd> 
<dt>Dancer2::Template::TemplateFlute (Flute)</dt> 
<dd>A template engine focused on separating logic from presentation. Templates contain no logic and are designer-friendly.</dd> 
<dt>Dancer2::Template::Tiny (Template::Tiny)</dt> 
<dd>A minimalistic template engine with limited features. Suitable for small projects or when you need a simple, lightweight option.</dd> 
<dt>Dancer2::Template::Simple</dt> 
<dd>A basic and straightforward templating engine. Not recommended unless you are migrating applications from Dancer 1 built with Dancer::Template::Simple.</dd> 
<dt>Dancer2::Template::Mustache (&lt;Mustache:https://mustache.github.io/&gt;, Dancer2::Template::Mustache)</dt> 
<dd>A logic-less template engine with a strong emphasis on separation of logic and presentation. Great for consistent rendering across different languages and platforms.</dd> 
<dt>Dancer2::Template::Handlebars (Handlebars, Text::Handlebars)</dt> 
<dd>An extension of Mustache with additional features like helpers and more expressive templates. Ideal for complex templates that still maintain a clean and readable structure.</dd> 
<dt><b>Dancer2::Template::Haml</b> (HAML &lt;https://haml.info/&gt;, Text::Haml)</dt> 
<dd>A clean and concise templating system that uses indentation to define HTML elements. Perfect for those who prefer a more human-readable approach to HTML templating.</dd>
</dl>
<p>Choose a template engine based on the complexity and requirements of your Danceyland application.</p> <h2>Sessions: Multi-Day Passes</h2>
<p>Sessions are like multi-day or season passes for visitors. They allow visitors to return to the park multiple times without having to buy a new ticket each time.</p> <h3>The importance of state</h3>
<p>HTTP and HTTPS are stateless protocols, meaning each request from a client to a server is independent. The server processes each request and responds, but it doesn’t remember past interactions. Therefore, each new request must include all necessary information, as the server doesn’t retain any “state” between requests — this is something developers must implement if needed.</p>
<p>This lack of memory between requests is why web frameworks use <b>session</b> <b>management</b>. Sessions allow servers to remember users' actions across multiple requests, creating a sense of continuity, or &quot;state.&quot; To do this, web frameworks often rely on <b>cookies</b> — small pieces of data stored in the browser. When a client connects, the server assigns a unique session ID stored in a cookie, which the browser sends with each request. This session ID allows the server to &quot;remember&quot; the user's previous interactions, making it possible to build personalized and seamless web experiences.</p>
<p>The following section explains how to manage sessions with Dancer2.</p> <h3>Managing visitor sessions</h3>
<p>To create or update a session, use the &quot;session&quot; keyword. Sessions store data across multiple requests using a unique session ID.</p>

<pre>    set session =&gt; 'Simple';
    get '/login' =&gt; sub {
        session user =&gt; 'John Doe';
        return &quot;Welcome back, John Doe!&quot;;
    };
    get '/profile' =&gt; sub {
        my $user = session('user');
        return &quot;User profile for: $user&quot;;
    };
</pre>
<ul> <li>A session stores the user information once they log in.</li> <li>The &quot;/login&quot; route initiates a session for the user.</li> <li>The &quot;/profile&quot; route retrieves the user information from the session.</li>
</ul>
<p><i>New Keywords</i></p>
<dl> 
<dt>set</dt> 
<dd>This keyword is used to configure settings for your application, like setting the session engine:  <pre>    set session =&gt; 'Simple';
    </pre> </dd> 
<dt>session</dt> 
<dd>This keyword is used to store and retrieve session data:  <pre>    session user =&gt; 'John Doe';  # Store data
    my $user_1 = session('user');  # Retrieve data
    my $user_2 = session-&gt;read('user');  # Also retrieves data
    </pre> </dd>
</dl>
<p><i>Changing the Session ID</i></p>
<p>For security reasons, you might want to change the session ID, especially after a user logs in. This can help prevent session fixation attacks &lt;https://owasp.org/www-community/attacks/Session_fixation&gt;.</p>

<pre>    get '/secure-login' =&gt; sub {
        my $username = body_parameters-&gt;get( 'username' );
        session user =&gt; $username;
        app-&gt;change_session_id;  # Change the session ID
        return &quot;Welcome back, $username!&quot;;
    };
</pre>
<p><i>Destroying Sessions</i></p>
<p>To log the user out and destroy the session, use the &quot;app-&gt;destroy_session&quot;.</p>

<pre>    get '/logout' =&gt; sub {
        app-&gt;destroy_session;
        return &quot;You have been logged out.&quot;;
    };
</pre> <h3>Configuring the Session Engine</h3>
<p>Dancer2 supports various session engines that determine how and where session data is stored. You can configure the session engine in the &quot;config.yml&quot; file:</p>

<pre>    session: &quot;Simple&quot;
    session_options:
      cookie_name: &quot;danceyland_session&quot;
      expires: 3600
</pre>
<p>This configuration uses the &quot;Simple&quot; session engine, storing session data in memory, and sets the session to expire in one hour.</p> <h3>Session Storage Backends</h3>
<p>Dancer2 supports multiple session storage backends, allowing you to choose how and where to store session data.</p>
<dl> 
<dt>Dancer2::Session::Simple</dt> 
<dd>Stores session data in memory. Suitable for development and testing but not recommended for production due to its non-persistent nature.</dd> 
<dt>Dancer2::Session::YAML</dt> 
<dd>Stores session data in a YAML file. It's useful for development and debugging, but not well suited for production.</dd> 
<dt>Dancer2::Session::JSON</dt> 
<dd>Stores session data in a JSON file. Similar restrictions to the YAML session engine.</dd> 
<dt>Dancer2::Session::Cookie</dt> 
<dd>Stores session data within the user's browser as a cookie. Data is not stored server-side. Good for lightweight sessions.</dd> 
<dt>Dancer2::Session::PSGI</dt> 
<dd>Leverages PSGI's built-in session management. Useful if you want to delegate session handling to the PSGI server, or if you are sharing session data with non-Dancer2 applications.</dd> 
<dt>Dancer2::Session::DBI</dt> 
<dd>Stores session data in a database using DBI. Ideal for larger applications that require a robust and scalable storage solution.</dd> 
<dt>Dancer2::Session::Redis</dt> 
<dd>Stores session data in a Redis database. Suitable for high-performance, distributed, and scalable session storage.</dd> 
<dt>Dancer2::Session::Sereal</dt> 
<dd>Uses Sereal for fast, compact session serialization. Suitable for high-performance applications requiring efficient serialization.</dd> 
<dt>Dancer2::Session::CHI</dt> 
<dd>Uses the CHI caching framework for session storage. Flexible and supports various caching backends like memory, file, and databases.</dd> 
<dt>Dancer2::Session::Memcached</dt> 
<dd>Stores session data in a Memcached server. Suitable for distributed environments requiring quick access to session data.</dd> 
<dt>Dancer2::Session::MongoDB</dt> 
<dd>Stores session data in a MongoDB database. Ideal for applications requiring a NoSQL storage solution.</dd>
</dl>
<p>Choose a session backend based on the complexity and storage needs of your Danceyland application.</p> <h2>Cookies</h2>
<p>Cookies are small pieces of data stored on the client's browser, not just goodies available for purchase in Danceyland. They are often used to keep track of session information and user preferences.</p>
<p>Sessions in Dancer2 use cookies to store the session ID on the client's browser.</p> <h3>Setting and Updating Cookies</h3>
<p>You can set a cookie using the &quot;cookie&quot; keyword. To update a cookie, simply set it again with a new value:</p>

<pre>    get '/set-cookie' =&gt; sub {
        cookie 'visitor' =&gt; 'regular';
        return &quot;Cookie has been set!&quot;;
    };
</pre>
<p>This route sets a cookie named &quot;visitor&quot; with the value &quot;regular&quot;.</p> <h3>Retrieving Cookies</h3>
<p>To retrieve a cookie, use the &quot;cookie&quot; keyword with the cookie's name:</p>

<pre>    get '/get-cookie' =&gt; sub {
        my $visitor_type = cookie('visitor');
        return &quot;Visitor type: $visitor_type&quot;;
    };
</pre>
<p>This route retrieves the value of the &quot;visitor&quot; cookie.</p>
<p>To retrieve all cookies, use the &quot;cookies&quot; keyword:</p>

<pre>    get '/check-cookies' =&gt; sub {
        my $cookies = cookies;
        for my $name ( keys $cookies-&gt;%* ) {
            debug &quot;You have a cookie named $name&quot;;
            # Do other stuff...
        }
    }
</pre> <h3>Multiple Values Per Cookie</h3>
<p>Cookie values can be multi-valued. cookie('name') returns the first value in scalar context and all values in list context.</p>

<pre>    my $visitor  = cookie('visitor'); # single value
    my @visitors = cookie('visitor'); # multiple values (list context)
</pre>
<p>However, you can also call the methods &quot;value&quot; (for either scalar/list contexts), or &quot;values&quot; for list only context:</p>

<pre>    my $cookie   = cookies-&gt;{'name'};
    my $visitor  = $cookie-&gt;value();
    my @visitors = $cookies-&gt;values();
    # this also works, similar to the DSL keyword 'cookie'
    my @visitors = $cookie-&gt;value();
</pre> <h3>Deleting Cookies</h3>
<p>To delete a cookie, set it with an expiration time in the past:</p>

<pre>    get '/delete-cookie' =&gt; sub {
        cookie 'visitor' =&gt; 'expired', expires =&gt; '-1d';
        return &quot;Cookie has been deleted.&quot;;
    };
</pre>
<p>This route deletes the &quot;visitor&quot; cookie by setting its expiration date to a past date.</p> <h2>Error Handling: Managing Ride Breakdowns and Other Park Issues</h2>
<p>Just like managing ride breakdowns or out-of-stock concessions in a theme park, error handling in a web application involves dealing with unexpected issues gracefully.</p> <h3>Why should we fail gracefully?</h3>
<p>Regardless if a problem is one we can control or not, not handling a problem</p>
<p>Whether or not a problem is one we can predict, handing errors in a poor or disruptive way can really ruin a visitor's day at the park. It may not be as rude as the pretzel vendor that yells at you for not leaving a tip, but it can certainly sour a vistor for future visits.</p>
<p>Errors happen. Handling errors in a predictable, friendly manner can make all the difference. Give visitors a friendly message that explains what went wrong, and if you can still provide them with some limited park functionality, then do so.</p>
<p><i>500 - the error of last resort</i></p>
<p>When a 500 error occurs, either it means the park operators didn't think to check for a particular error, or something absolutely unpredictable happened (a gust of wind knocked a tree branch across a park walkway).</p>
<p>When issuing a 500 error, try not to give away too much information (such as a stack trace) so as to not give a potential attacker too much information.</p>
<p>Try to catch as many things as you can. Sending a 500 error isn't the end of park operations, but they should show up sparingly, at worst.</p>
<p><i>Handling Errors When a Ride is Closed</i></p>

<pre>    get '/roller-coaster' =&gt; sub {
        status 'service_unavailable';
        return &quot;Sorry, the roller coaster is currently closed for maintenance.&quot;;
    };
</pre>
<p>This route catches the request to the roller coaster when it's closed and returns a friendly error message.</p> <h3>Error Pages</h3>
<p>You can define custom error pages to provide a friendly message to your users when something goes wrong.</p>
<p>To create a custom error page, place a template in the &quot;views&quot; directory named after the error code, like &quot;views/404.tt&quot;:</p>

<pre>    &lt;h1&gt;Oops! Page Not Found&lt;/h1&gt;
    &lt;p&gt;The page you are looking for does not exist in Danceyland.&lt;/p&gt;
</pre>
<p>This custom page will be displayed whenever a 404 error occurs.</p> <h3>New Keywords</h3>
<dl> 
<dt>status</dt> 
<dd>Status sets the HTTP status code that is returned by response from Dancer2. It can be specified as either a number (&quot;status 404&quot;), or its lower-case name (&quot;status 'not_found'&quot;).</dd> 
<dt>halt</dt> 
<dd>The &quot;halt&quot; keyword immediately stops the processing of the current route and sends a response back to the client:  <pre>    get '/restricted' =&gt; sub {
        halt &quot;Access denied!&quot; unless session('is_admin');
        return &quot;Welcome to the restricted area.&quot;;
    };
    </pre> <p>In this example, if the visitor is not an admin, &quot;halt&quot; stops execution and returns &quot;Access denied!&quot;.</p> </dd> 
<dt>send_error</dt> 
<dd>The &quot;send_error&quot; keyword sends an error response with a specific status code:  <pre>    get '/data' =&gt; sub {
        my $data = fetch_data();
        send_error &quot;Data not found&quot;, 404 unless $data;
        return $data;
    };
    </pre> <p>This example sends a 404 error response if the data is not found.</p> </dd>
</dl> <h2>Static Files and File Uploads</h2>
<p>In Danceyland, we don't just offer thrilling rides; we also serve files! Whether you’re providing a downloadable park map or processing guest photo uploads, Dancer2 has you covered.</p> <h3>Serving Static Files from Dancer2</h3>
<p>Sometimes you want to make certain information (in the form of files) available to visitors without asking them to stand in line. Dancer2 makes serving static files easy.</p>
<p><i>From a Directory</i></p>
<p>By default, Dancer2 serves static files from the &quot;public&quot; directory in your app. Just place your files (like images or PDFs) in the &quot;public&quot; folder, and they’ll be accessible at &quot;/static/path&quot;:</p>

<pre>    # Access the file public/images/logo.png via
    http://danceyland.local/static/images/logo.png
</pre>
<p><i>Sending Static Files from a Route Handler</i></p>
<p>You can also serve static files programmatically from a route handler using &quot;send_file&quot;:</p>

<pre>    get '/download-map' =&gt; sub {
        send_file 'park-map.pdf', content_type =&gt; 'application/pdf';
    };
</pre>
<p>Using &quot;send_file&quot; immediately exits the current route.</p>
<p><i>When Might You Not Want to Serve Static Files?</i></p>
<p>While serving static files is convenient, there are times when you may not want to do it directly:</p>
<ul> <li>You want to offload static content delivery to a CDN (Content Delivery Network) for performance.</li> <li>You need fine-grained access control on your files.</li> <li>Your static content is large or frequently changing, and you'd prefer a more scalable solution.</li>
</ul>
<p><i>How to Disable Static File Serving</i></p>
<p>If you'd prefer not to serve static files from your Dancer2 app, you can disable it in your &quot;config.yml&quot; file:</p>

<pre>    static: 0
</pre>
<p>Now, all file requests will be routed through your handlers or passed to another service.</p> <h3>Using &quot;send_file&quot; to Deliver Files from Memory</h3>
<p>You’re not limited to files on disk! You can use &quot;send_file&quot; to deliver files created or stored in memory:</p>

<pre>    get '/dynamic-file' =&gt; sub {
        my $data = &quot;This is a dynamically generated file.&quot;;
        return send_file(\$data, content_type =&gt; 'text/plain', filename =&gt; 'dynamic.txt');
    };
</pre>
<p>In this example, we generate a file on-the-fly and send it back to the user.</p> <h3>Handling File Uploads</h3>
<p>If guests are submitting photos or other files at Danceyland, you'll need to handle file uploads. Dancer2 makes it easy with the &quot;upload&quot; keyword:</p>

<pre>    post '/upload-photo' =&gt; sub {
        my $upload = upload('photo');
        return &quot;No file uploaded&quot; unless $upload;
        my $filename = $upload-&gt;filename;
        my $filehandle = $upload-&gt;file_handle;
        open my $out, '&gt;', &quot;/uploads/$filename&quot; or die &quot;Failed to open: $!&quot;;
        while (&lt;$filehandle&gt;) {
            print $out $_;
        }
        close $out;
        return &quot;Uploaded $filename successfully!&quot;;
    };
</pre> <h3>Working with Paths and Directories</h3>
<p>Dancer2 provides keywords for navigating paths and directories, similar to navigating Danceyland.</p>
<p><i>path</i></p>
<p>Navigating through Danceyland requires clear paths and an understanding of the surroundings. In Dancer2, the &quot;path&quot; keyword allows you to create a path from several different directories: <br/> use Dancer2;</p>

<pre>    get '/attraction/:name' =&gt; sub {
        my $current_path = path( '/the', 'road', 'less', 'traveled' );
        return &quot;You're visiting: $current_path&quot;;
    };
</pre>
<p><i>dirname</i></p>
<p>Given a path through Danceyland, like above, &quot;dirname&quot; will tell you the directory you are located in:</p>

<pre>    use Dancer2;
    get '/resource' =&gt; sub {
        my $file_path = '/path/to/danceyland/config.yml';
        my $directory = dirname($file_path);
        return &quot;Config file is located in: $directory&quot;;
    };
</pre> <h3>Keywords Covered</h3>
<dl> 
<dt>send_file</dt> 
<dd>Used to send a file, either from disk or memory, to the client.</dd> 
<dt>upload</dt> 
<dd>Used to retrieve an uploaded file.</dd>
</dl> <h2>Configuration, Startup, Initialization, Versioning</h2>
<p>Danceyland needs its rides and attractions to work just right, and so does your Dancer2 app. Configuration is key to ensuring your app runs smoothly in every environment.</p> <h3>How Do Environments Help Us Configure Our Applications?</h3>
<p>Dancer2 uses environments (such as &quot;development&quot; or &quot;production&quot;) to customize configuration depending on where the app is running. This allows you to tweak things like logging, error reporting, or even database connections, based on your environment.</p>

<pre>    environments:
      development:
        logger: &quot;console&quot;
        show_errors: 1
      production:
        logger: &quot;file&quot;
        show_errors: 0
</pre>
<p>All of your applications will use <i>config.yml</i>, which is the base configuration across <b>all</b> of your application's environments. It is here where you will configure such things as your template engine and other extensions/settomgs that do not change across environments.</p> <h3>Using Environment-Specific Config Files</h3>
<p>You can create environment-specific config files, like &quot;production.yml&quot; and &quot;development.yml&quot;, in the <i>environments</i> directory. Dancer2 will load the environment-specific file after the main config, applying those settings last.</p>
<p>You are not limited to the environment names used; different projects and companies will have different requirements and different environments.</p>
<p>Applications are not limited to YAML-based configuration files. Dancer2 supports config files in any format supported by Config::Any, including JSON and Apache-style configs.</p> <h3>Config File Resolution Order</h3>
<p>Dancer2 resolves configuration in the following order:</p>
<ul> <li>&quot;config.yml&quot;</li> <li>Environment-specific config (e.g., &quot;environments/development.yml&quot;)</li> <li>Settings in the environment or explicitly set during runtime (using the &quot;set&quot; keyword)</li>
</ul> <h3>Accessing Configuration Information</h3>
<p>You can access configuration values in your app using the &quot;config&quot; keyword.</p>
<p>Example:</p>

<pre>    get '/info' =&gt; sub {
        my $app_name = config-&gt;{'appname'};
        return &quot;Welcome to $app_name!&quot;;
    };
</pre> <h3>Using &quot;set&quot; Explicitly</h3>
<p>You can explicitly set configuration values using the &quot;set&quot; keyword.</p>
<p>Example:</p>

<pre>    set session =&gt; 'Simple';
    set logger =&gt; 'console';
</pre> <h3>Plugin Configuration</h3>
<p>You can configure plugins in your &quot;config.yml&quot; file under the &quot;plugins&quot; section.</p>
<p>Example:</p>

<pre>    plugins:
      Database:
        driver: 'SQLite'
        database: 'danceyland.db'
</pre> <h3>Startup and Initialization</h3>
<p>Some keywords can help prepare Danceyland to start operations in the morning, while others offer you insider access to critical areas of the park. Let's take a look at what some of these are,</p>
<p><i>Accessing the Application Object</i></p>
<p>Sometimes, you really have to get your hands dirty and go behind the scenes of things at Danceyland. The &quot;app&quot; keyword gives you access to the application object (of type Dancer2::Core::App) to change configuration or perform certain functions. Another keyword, &quot;dancer_app&quot;, also lets you access the application object.</p>
<p><i>Running Code at Startup</i></p>
<p>The &quot;prepare_app&quot; keyword takes a coderef that will be run once at the start of your application. If there is any one-time setup that needs to be performed (like starting up another service, connecting to a service, initializing a cache, etc.), &quot;prepare_app&quot; will give you a place to do this.</p>
<p>For example:</p>

<pre>    prepare_app {
        debug &quot;Starting our morning prep work&quot;;
        $rides-&gt;power_on();
        $vendors-&gt;prep_food();
        debug &quot;Open for business!&quot;;
    };
</pre>
<p><i>Starting the Application</i></p>
<p>The traditional way of kicking things off at Danceyland was to, well, dance!</p>

<pre>    use Dancer2;
    get '/' =&gt; sub {
        return 'Welcome to Danceyland!';
    };
    dance;
</pre>
<p>As time passed and things changed, dancing wasn't always the right way to start the day. &quot;to_app&quot; became tbe better and preferred way to start our Dancer2 applications. &quot;psgi_app&quot; may also be used.</p>
<p><i>Versioning and Compatibility</i></p>
<p>As Danceyland introduces new attractions, it's essential to ensure they align with the park's current standards. In the realm of Dancer2, you can use &quot;dancer_version&quot; to retrieve the full version number of your framework, aiding in maintaining compatibility and leveraging the latest features:</p>

<pre>    use Dancer2;
    return &quot;Running on Dancer2 version &quot; . dancer_version;
</pre>
<p>&quot;dancer_major_version&quot; provides the major version of Dancer2, helping in ensuring compatibility with plugins or external components:</p>

<pre>    use Dancer2;
    return &quot;Running on Dancer2 major version &quot; . dancer_major_version;
</pre> <h3>New Keywords</h3>
<dl> 
<dt>app</dt> 
<dd>Returns the application object. App object is a Dancer2::Core::App.</dd> 
<dt>config</dt> 
<dd>Retrieves configuration values.</dd> 
<dt>dance</dt> 
<dd>Starts the application. Not recommended.</dd> 
<dt>dancer_app</dt> 
<dd>Returns the application object. Synonym for &quot;app&quot;.</dd> 
<dt>dancer_major_version</dt> 
<dd>Returns the major version of Dancer2.</dd> 
<dt>dancer_version</dt> 
<dd>Returns the full version number of Dancer2.</dd> 
<dt>prepare_app</dt> 
<dd>Runs a coderef at the start of your application only.</dd> 
<dt>psgi_app</dt> 
<dd>Synonym for &quot;to_app&quot;.</dd> 
<dt>set</dt> 
<dd>Explicitly sets configuration options.</dd> 
<dt>setting</dt> 
<dd>Returns the value of the specified config setting.</dd> 
<dt>to_app</dt> 
<dd>Returns a coderef to your application, to be started by a Plack server.</dd> 
<dt>var</dt> 
<dd>Set and retrieve a temporary named value within your application.</dd> 
<dt>vars</dt> 
<dd>Returns a hashref or all temporary variables/values in your application.</dd>
</dl> <h2>Logging</h2>
<p>Just like monitoring the lines for the roller coasters, logging helps you keep track of what’s happening in your Dancer2 app.</p> <h3>Why Should We Log?</h3>
<p>Logging is important for tracking errors, performance, and overall activity in your app. It helps you understand what’s going right (or wrong) in Danceyland.</p>
<p><i>What Types of Things Might We Want to Log?</i></p>
<ul> <li>Errors (e.g., a ride breaking down)</li> <li>Important events (e.g., a new guest registering)</li> <li>Debug information (e.g., the details of a request)</li>
</ul> <h3>Configuring Logging in Your Dancer2 App</h3>
<p>You can configure logging in your &quot;config.yml&quot; file:</p>

<pre>    logger: &quot;console&quot;
    log: &quot;debug&quot;
</pre>
<p>This configuration sends logs to the console and logs all messages at the &quot;debug&quot; level or higher.</p> <h3>Logging Your Own Messages</h3>
<p>You can log your own messages using the logging keywords:</p>

<pre>    debug &quot;This is a debug message.&quot;;
    info &quot;A new user has registered.&quot;;
    warning &quot;The ride is slowing down!&quot;;
    error &quot;The roller coaster broke down!&quot;;
</pre> <h3>Link to Extending Section</h3>
<p>For more information on extending the logger or creating custom loggers, refer to the Extending section.</p> <h3>Keywords Covered</h3>
<dl> 
<dt>debug</dt> 
<dd>Logs a debug-level message.</dd> 
<dt>info</dt> 
<dd>Logs an info-level message.</dd> 
<dt>warning</dt> 
<dd>Logs a warning-level message.</dd> 
<dt>error</dt> 
<dd>Logs an error-level message.</dd> 
<dt>log</dt> 
<dd>Logs a message at the specified log level:  <pre>    log( debug =&gt; 'This is a debug message' );
    </pre> </dd>
</dl> <h2>Testing</h2>
<p>Testing is essential to ensure that Danceyland's attractions are safe and fun — and the same goes for your Dancer2 app.</p> <h3>Why Test?</h3>
<p>Testing helps you find bugs before your guests (users) do. It ensures that your app behaves as expected, even when things get complicated. Tests help ensure that you don't accidentally break existing functionality when making changes to your application.</p> <h3>Example: Using &quot;Plack::Test&quot;</h3>
<p>&quot;Plack::Test&quot; allows you to test your app’s behavior without spinning up a web server:</p>

<pre>    use Plack::Test;
    use HTTP::Request::Common;
    use MyApp;
    test_psgi app =&gt; MyApp-&gt;to_app, client =&gt; sub {
        my $cb = shift;
        my $res = $cb-&gt;(GET &quot;/&quot;);
        like $res-&gt;content, qr/Welcome to Danceyland/, &quot;Home page works!&quot;;
    };
</pre> <h3>Example: Using &quot;Test::WWW::Mechanize::PSGI&quot;</h3>
<p>&quot;Test::WWW::Mechanize::PSGI&quot; provides a more user-friendly interface for testing your app, making it easier to simulate interactions:</p>

<pre>    use Test::WWW::Mechanize::PSGI;
    use MyApp;
    my $mech = Test::WWW::Mechanize::PSGI-&gt;new( app =&gt; MyApp-&gt;to_app );
    $mech-&gt;get_ok('/');
    $mech-&gt;content_contains('Welcome to Danceyland');
</pre> <h3>More Information</h3>
<p>For more in-depth coverage of testing in Dancer2, check out Dancer2::Manual::Testing.</p> <h2>Plugins</h2>
<p>Danceyland is full of exciting rides and attractions, but sometimes you need to add something extra—a little popcorn stand or a souvenir shop. That’s where plugins come in!</p> <h3>What Are Plugins?</h3>
<p>Plugins in Dancer2 are reusable modules that extend your app's functionality. Whether it's connecting to a database, handling authentication, or integrating with third-party services, plugins make it easy to add features to your Dancer2 app without reinventing the wheel.</p> <h3>Why Do We Need Plugins?</h3>
<p>Plugins allow you to add functionality without having to reinvent the wheel. Need authentication? Validation? Plugins are there to help you focus on building the fun stuff, while they handle the heavy lifting.</p>
<p>Examples:</p>
<dl> 
<dt>Dancer2::Plugin::Auth::Tiny</dt> 
<dd>Dancer2::Plugin::Auth::Tiny provides a simple and easy way to protect your routes with minimal authentication logic. For example, you can restrict access to certain routes with this plugin.</dd> 
<dt>Dancer2::Plugin::DataTransposeValidator</dt> 
<dd>Dancer2::Plugin::DataTransposeValidator allows you to validate incoming data using Data::Transpose, giving you flexibility when handling forms and other user inputs.</dd>
</dl> <h3>How to Write a Plugin?</h3>
<p>Writing a plugin for Dancer2 is as simple as creating a module that hooks into the Dancer2 app lifecycle. It’s a fun ride! For detailed guidance on writing plugins, refer to Dancer2::Manual::Extending.</p> <h2>Complete Guide to Keywords</h2>
<p>Danceyland has its own lingo that makes it easy to construct and interact with your park, and with other developers working on the park. Dancer2 provides you with a DSL (Domain-Specific Language) which makes it easy to implement, maintain, and extend your applications. You've already learned many of these keywords, but there are additional ones that provide even greater functionality.</p>
<p>See the keyword guide for a complete list of keywords provided by Dancer2.</p> <h2>Advanced Topics</h2>
<p>Danceyland isn’t just for beginners—there’s always more to explore. Here are some advanced features of Dancer2 that will take your app to the next level.</p> <h3>Composing an App with &quot;appname&quot;</h3>
<p>In a theme park as vast as Danceyland, sometimes you need different sections, like the Magical Kingdom or Actionland. Similarly, Dancer2 allows you to build separate applications, but unite them together under a single name using the &quot;appname&quot; keyword, so each section can have its own unique routing and logic.</p>
<p><i>Example: Composing multiple apps with </i><i>&quot;appname&quot;</i><i> into one app</i></p>
<p>Using &quot;appname&quot;, you can compose different apps within one big web app. Each package can have its own Perl namespace but uses the same Dancer2 namespace, so the routes are all available in the one application.</p>

<pre>    # In file MagicApp.pm
    package MagicApp;
    use Dancer2 appname =&gt; 'MainApp';
    get '/wand-shop' =&gt; sub {
        return &quot;Welcome to the Wand Shop in the Magic Kingdom!&quot;;
    };
    # In file ActionApp.pm
    package ActionApp;
    use Dancer2 appname =&gt; 'MainApp';
    get '/thrill-rides' =&gt; sub {
        return &quot;Ready for the thrill rides in Actionland?&quot;;
    };
    # in MainApp.pm
    package MainApp;
    use Dancer2;
    use MagicApp;
    use ActionApp;
    # In the handler
    use MainApp;
    MainApp-&gt;to_app();
</pre>
<p>In this example, the &quot;MagicApp&quot; package defines routes for the Magical Kingdom, and the &quot;ActionApp&quot; package defines routes for Actionland - both using &quot;appname =&gt; 'MainApp'&quot;.</p> <h3>Manually Adjusting MIME settings</h3>
<p>In Danceyland, each attraction offers a unique experience, much like how different content types are handled in your application. The &quot;mime&quot; keyword provides access to your applicaion's MIME processing object, Dancer2::Core::MIME:</p>

<pre>    use Dancer2;
    get '/file/:name' =&gt; sub {
        my $filename = route_parameters-&gt;get('name');
        my $file_path = &quot;/path/to/files/$filename&quot;;
        my $content_type = mime-&gt;for_file($filename);
        send_file($file_path, content_type =&gt; $content_type);
    };
</pre> <h3>Adding Additional Response Headers</h3>
<p>In Danceyland, enhancing visitor experience often involves adding new signposts without replacing existing ones. Similarly, in Dancer2, the &quot;push_response_header&quot; keyword allows you to add new values to an existing response header without overwriting its current content. This is particularly useful for headers like &quot;Set-Cookie&quot;, where multiple values might be necessary:</p>

<pre>    use Dancer2;
    get '/set_cookies' =&gt; sub {
        push_response_header 'Set-Cookie' =&gt; 'user=alice';
        push_response_header 'Set-Cookie' =&gt; 'theme=light';
        return &quot;Cookies have been set.&quot;;
    };
</pre>
<p>In this example, two cookies are added to the response without overwriting each other.</p> <h3>Automatic Serializing and Deserializing Data</h3>
<p>In Danceyland, sometimes we need to provide data to our visitors in different formats, like JSON, YAML, or XML. Dancer2 makes serializing data a breeze. You can even configure Dancer2 to automatically serialize your responses based on the content type requested by the client.</p>
<p><i>Example: Serializing JSON for output</i></p>

<pre>    set serializer =&gt; 'JSON';
    get '/ride-info' =&gt; sub {
        return { name =&gt; 'Roller Coaster', status =&gt; 'Open' };
    };
</pre>
<p>With this setup, the response will automatically be serialized to JSON when requested.</p>
<p><i>Example: Deserializing JSON from input</i></p>
<p>Dancer2 can also deserialize incoming requests automatically when a serializer is enabled. If the client sends JSON data, it will be automatically parsed.</p>

<pre>    post '/update-ride' =&gt; sub {
        my $data = request-&gt;data;  # Automatically deserialized JSON input
        return &quot;Ride updated: &quot; . $data-&gt;{name};
    };
</pre>
<p>Here, the incoming request body is JSON, and Dancer2 deserializes it into a Perl data structure that you can access through &quot;request-&gt;data&quot;.</p> <h3>Manual Serializing and Deserializing</h3>
<p>Dancer2 also provides manual serialization methods for specific use cases where automatic serialization isn't enough, or can't be used.</p>
<p><i>&quot;send_as&quot;</i><i></i></p>
<p>&quot;send_as&quot; allows you to manually serialize your response in a specific format like JSON or YAML. This is useful when you need explicit control over the response format:</p>

<pre>    get '/info' =&gt; sub {
        return send_as JSON =&gt; { name =&gt; 'Danceyland', status =&gt; 'open' };
    };
</pre>
<p>Here, &quot;send_as&quot; explicitly returns the response as JSON.</p>
<p><i>&quot;encode_json&quot;</i><i></i></p>
<p>In managing Danceyland, park data comes and goes in various formats. Dancer2 provides tools to handle these formats efficiently. The &quot;encode_json&quot; keyword allows you to serialize a Perl data structure into a JSON string:</p>

<pre>    use Dancer2;
    get '/data' =&gt; sub {
        my $data = { attraction =&gt; 'Roller Coaster', status =&gt; 'open' };
        return encode_json($data);
    };
</pre>
<p>&quot;encode_json&quot; expects character data and returns UTF-8 encoded bytes.</p>
<p>Since you are manually serializing the response data, the serialization hooks provided by Dancer2 are not called. See &quot;Hooks&quot; for more information.</p>
<p><i>&quot;to_json&quot;</i><i></i></p>
<p>&quot;to_json&quot; converts a Perl data structure to a JSON string. It's useful when you want to manually prepare JSON data before sending it:</p>

<pre>    my $json_string = to_json({ name =&gt; 'Danceyland', status =&gt; 'open' });
</pre>
<p>You likely want to use &quot;encode_json&quot; instead. Both return UTF-8 encoded bytes, but &quot;encode_json&quot; makes the intent explicit.</p>
<p><i>&quot;decode_json&quot;</i><i></i></p>
<p>You can decode incoming JSON payloads from the client with the &quot;decode_json&quot; keyword; it deserializes a JSON string into a Perl data structure:</p>

<pre>    use Dancer2;
    post '/update' =&gt; sub {
        my $json_data = request-&gt;body;
        my $data = decode_json($json_data);
        # Now, do something with it...
    };
</pre>
<p>Since you are manually deserializing the incoming JSON, the serialization hooks will not run.</p>
<p><i>&quot;from_json&quot;</i><i></i></p>
<p>&quot;from_json&quot; also decodes JSON to a Perl data structure. The input is expected to be UTF-8 encoded bytes.</p>
<p><i>&quot;to_yaml&quot;</i><i></i></p>
<p>&quot;to_yaml&quot; takes a Perl datastructure and converts it to a YAML string.</p>
<p><i>&quot;from_yaml&quot;</i><i></i></p>
<p>Similarly, &quot;from_yaml&quot; lets you deserialize a YAML string into a Perl data structure:</p>

<pre>    use Dancer2;
    get '/config' =&gt; sub {
        my $yaml_data = request-&gt;body;
        my $data = from_yaml($yaml_data);
        # Now, do something with $data...
    };
</pre>
<p><i>&quot;to_dumper&quot;</i><i></i></p>
<p>Deserializes a string to a Data::Dumper-compatible data structure.</p>
<p><i>&quot;from_dumper&quot;</i><i></i></p>
<p>Takes a data structure produced from Data::Dumper and serializes it to a string.</p> <h3>Hooks</h3>
<p>Hooks are like special backstage passes at Danceyland. They give you special access by allowing you to execute code at specific points in the request/response cycle. You can use them to modify requests, responses, or even add your own logic before or after routes are processed.</p>
<p><i>Using Hooks with </i><i>&quot;vars&quot;</i></p>
<p>Sometimes you want to share information across routes. You can use hooks to store data using &quot;vars&quot;, making it available for later routes:</p>

<pre>    hook before =&gt; sub {
        my $request = request;
        vars-&gt;{visitor_id} = &quot;VIP-&quot; . $request-&gt;address;
    };
    get '/vip-area' =&gt; sub {
        return &quot;Welcome, &quot; . vars-&gt;{visitor_id} . &quot;!&quot;;
    };
</pre>
<p>In this example, we store the visitor’s ID (based on their IP address) in the &quot;vars&quot; keyword during the &quot;before&quot; hook. That value is later used in the &quot;/vip-area&quot; route to personalize the response.</p>
<p><i>Request Hooks</i></p>
<p>At the ticket booth just inside the entrance of Danceyland, the friendly gatekeeper scans every visitor's pass and gives them a sticker as they pass into the park:</p>

<pre>    hook before =&gt; sub {
        var sticker =&gt; 1;
    };
</pre>
<p>The &quot;before&quot; hook runs before any other code just before each request is handled. In this example, we set a var, &quot;sticker&quot;, that can be used later in the request.</p>
<p>As each visitor leaves, a park employee stamps each person's hand so they can be readmitted later in the day:</p>

<pre>    hook after =&gt; sub {
        my $user = var user;
        $user-&gt;stamp_hand;
    };
</pre>
<p>For this example, An object representing a user was stored in a var earlier in the request. On the user's way out (via the &quot;after&quot; hook), their hand gets stamped, and could be checked the next time the user enters the park to skip buying another ticket.</p>
<p><i>Template Hooks</i></p>
<p>At Danceyland’s Caricature Corner, the brilliant artist <b>Picasso McGlitterpants</b> creates a sketch of every guest who stops by. The caricature goes through several phases before it’s ready to hang on your wall:</p>
<ul> <li>Before the sketch is drawn: Picasso sharpens their pencils</li> <li>While drawing: the artist sneaks in little embellishments</li> <li>When the sketch is done: Picasso proudly signs their masterpiece</li> <li>Before handing it to you: the park staff pops it into a fancy frame</li>
</ul>
<p>Before the sketching starts, Picasso ensures all the materials are in order:</p>

<pre>    hook before_template_render =&gt; sub {
        my $tokens = shift;
        # Picasso McGlitterpants sharpens their pencils and sets up the
        # paper before drawing begins.
        $tokens-&gt;{materials_ready} = 1;
    };
</pre>
<p>Template hooks allow you to manipulate data before or after a view (i.e., template) is rendered. &quot;materials_ready&quot; is added as a template token before the view gets rendered. That token is made available in the template as &quot;[% materials_ready %]&quot;.</p>
<p>When the sketch is finished, Picasso adds their signature (with extra glitter, of course) to make sure the caricature is authentic:</p>

<pre>    hook after_template_render =&gt; sub {
        my $content = shift;
        $$content .= &quot;\n\n-- Signed by Picasso McGlitterpants 🎨✨&quot;;
    };
</pre>
<p>This happens after the view/template is rendered, but before it is shown to the user.</p>
<p>Before the sketch is mounted, the artist sprinkles it with sparkles, making sure the presentation twinkles with Danceyland charm:</p>

<pre>    hook before_layout_render =&gt; sub {
        my ($tokens, $content) = @_;
        $tokens-&gt;{special_effects} = 'sparkles';
    };
</pre>
<p>Layout hooks apply after views are rendered, when the layout is going to be applied. The &quot;before_layout_render&quot; hook is run prior to the layout being applied. It's a useful place to check for things such as whether or not is authorized to view select content.</p>
<p>At the very end, just before the guest receives their caricature, the staff pops it into a silvery frame so it’s ready to hang at home:</p>

<pre>    hook after_layout_render =&gt; sub {
        my $content = shift;
        $$content = '&lt;div class=&quot;silver-frame&quot;&gt;' . $$content . &quot;&lt;/div&gt;&quot;;
    };
</pre>
<p>The &quot;after_layout_render&quot; hook is the last chance to alter content before being sent to the browser.</p>
<p><i>Error Handling Hooks</i></p>
<p>Even in Danceyland, sometimes the roller coaster gets stuck at the top, or the cotton candy machine makes a little too much fluff. That’s when our friendly park attendants step in!</p>
<p>Error hooks let you step in whenever something goes wrong in an application. Just like Danceyland staff rushing over with a smile and a toolkit, your error hook can log what happened, show a helpful message, or gently guide the guest to the right exit.</p>

<pre>    hook on_route_exception =&gt; sub {
        my ($error) = @_;
        warning &quot;Picasso McGlitterpants spilled glitter on the server: $error&quot;;
    };
</pre>
<p>Or you can catch a general error and provide your own response:</p>

<pre>    hook before_error =&gt; sub {
        my ($error) = @_;
        $error-&gt;message(&quot;Oops! One of the rides jammed. &quot; .
            &quot;Please enjoy a free churro while we fix it.&quot;);
    };
</pre>
<p>Other error hooks include:</p>
<ul> <li>init_error <p>This runs right after a new Dancer2::Core::Error object is built. The new error object is passed to the hook as an argument.</p> </li> <li>after_error <p>This hook is called right after error is thrown, and receives a Dancer2::Core::Response object as an argument.</p> </li> <li>on_hook_exception <p>This hook is special, and is only called when an exception is caught in another hook, just before logging it and rethrowing it higher.</p> <p>This hook receives as arguments:</p> </li>
</ul> <ul> <li>A Dancer2::Core::App object</li> <li>The error string</li> <li>The name of the hook where the exception occurred <p>The hook name is the full hook name (e.g. &quot;core.app.route_exception&quot;).</p> </li>
</ul> <p>If the function provided to &quot;on_hook_exception&quot; causes an exception itself, then this will be ignored (thus preventing a potentially recursive situation). However, it is still possible for the function to set a custom response and halt it (and optionally die), thus providing a method to render custom content in the event of an exception in a hook:</p>

<pre>    hook on_hook_exception =&gt; sub {
        my ($app, $error, $hook_name) = @_;
        $app-&gt;response-&gt;content(&quot;Oh noes! The popcorn machine &quot; .
            &quot;overheated and overflowed!&quot;);
        $app-&gt;response-&gt;halt;
    };
</pre> <p>Think of error hooks as the ever-present Danceyland helpers: they make sure that when a mishap occurs, guests are cared for and can keep smiling on their way to the next attraction.</p>
<p><i>File Rendering Hooks</i></p>
<p>File rendering hooks are triggered when static files are served:</p>

<pre>    hook before_file_render =&gt; sub {
        my $file_path = shift;
        debug &quot;Starting to serve file: $file_path&quot;;
    };
    hook after_file_render =&gt; sub {
        my $response = shift;
        debug &quot;Finished serving file.&quot;;
    };
</pre>
<p><i>Logging Hooks</i></p>
<p>Logging hooks can be used to give additional information or context to Danceyland maintenance workers when something breaks down, or to ride operators to help ensure smooth operation of rides:</p>

<pre>    hook 'engine.logger.before' =&gt; sub {
        my ( $logger, $level, @messages ) = @_;
        push @messages, 'Request ID: ' . vars-&gt;{request_id};
    };
    hook 'engine.logger.after' =&gt; sub {
        my ( $logger, $level, @messages ) = @_;
        if( $level eq 'error' ) {
            # Add code to send an email here
        }
    };
</pre>
<p>These hooks are useful when you want to prepend or append information to a log message, write messages out in a specific format, or take additional action based on message severity.</p>
<p><i>Serializer Hooks</i></p>
<p>Every great visit to Danceyland ends with a souvenir! Serializer hooks are the way Danceyland decides how to wrap up your experience before sending you home. Maybe you get your caricature rolled up in a tube, maybe it’s slipped into a glossy folder, or maybe Picasso McGlitterpants mails it to you as a postcard.</p>
<p>That’s what serializers do: they take the &quot;thing&quot; (your response) and package it in the right format (JSON, YAML, plain text, etc.) so you can carry it with you outside the park.</p>
<p>For example:</p>

<pre>    set serializer =&gt; 'JSON';
</pre>
<p>Now, every souvenir is neatly wrapped in shiny JSON paper.</p>
<p>And if you want a custom wrapper, you can hook into the serializer process yourself:</p>

<pre>    hook before_serializer =&gt; sub {
        my ($content) = @_;
        debug &quot;Preparing to wrap up: $content&quot;;
    };
    hook after_serializer =&gt; sub {
        my ($serialized) = @_;
        debug &quot;Souvenir has been wrapped: $serialized&quot;;
    };
</pre>
<p>So whenever you see serializer hooks, think of the Danceyland souvenir shop — the place that makes sure you don’t just have a memory, but also a neatly wrapped keepsake to take home.</p> <h3>Handlers</h3>
<p>Handlers are the rides that keep Danceyland running. Dancer2 provides several built-in handlers to manage files, pages, and routes. You can also create your own handlers to extend the park’s offerings.</p> <h3>File Handler</h3>
<p>The Dancer2::Handler::File component is used to serve static files, like images and stylesheets, from the &quot;public&quot; directory. It comes with two hooks; see the &quot;Hooks&quot; section for more information.</p> <h3>Auto Page Handler</h3>
<p>When a template matches a request, the Dancer2::Handler::AutoPage component is used. It automatically renders a template if one exists for the requested path.</p>
<p>If someone visits &quot;/about&quot; and there is a template called &quot;about.tt&quot;, the auto page handler will automatically render that template.</p> <h3>Writing Your Own Handlers</h3>
<p>You can create your own handler by consuming the Dancer2::Core::Role::Handler role. This allows you to define your own logic for processing routes:</p>

<pre>    package MyHandler;
    use Moo;
    with 'Dancer2::Core::Role::Handler';
    sub methods { qw(GET) }
    sub regexp { '/custom/:page' }
    sub code {
        return sub {
            my $app = shift;
            my $page = $app-&gt;request-&gt;params-&gt;{page};
            return &quot;You requested the custom page: $page&quot;;
        };
    }
    sub register {
        my ($self, $app) = @_;
        $app-&gt;add_route(
            method =&gt; $_,
            regexp =&gt; $self-&gt;regexp,
            code   =&gt; $self-&gt;code,
        ) for $self-&gt;methods;
    }
</pre> <h3>Middleware</h3>
<p>Middleware in Dancer2 is like the behind-the-scenes magic at Danceyland, like security or cleaning staff at Danceyland. It handles tasks between the request and response cycles, allowing you to modify or inspect the request/response without changing your app code.</p>
<p>You can easily add middleware using Plack, Dancer2’s underlying engine.</p> <h3>Why Use Middleware Instead of App Logic?</h3>
<p>You could, in theory, implement directly in your code everything that a middleware does. So why use middlewares? Middlewares allow you to modify the request/response cycle without changing your app’s core code. It’s useful for:</p>
<ul> <li>Managing sessions and cookies.</li> <li>Handling authentication.</li> <li>Compressing responses or managing headers.</li>
</ul>
<p>Middleware operates in-between the client’s request and the app’s response, providing flexibility and reducing duplication in your application logic.</p>
<p>Additionally, you can use middlewares across different code-bases. Given best practices, they would not be tied to a particular web application.</p>
<p><i>Adding Middlewares</i></p>

<pre>    builder {
        enable 'Session';
        enable 'Static', path =&gt; qr{^/(images|css)/}, root =&gt; './public';
        app;
    };
</pre>
<p>This example uses Plack middleware to manage sessions and serve static files.</p> <h3>Asynchronous Programming</h3>
<p>In Danceyland, we never want our visitors to wait in line! Sometimes, a task can take a long time, like fetching data from an external service. Asynchronous programming allows you to handle these tasks in the background, keeping your app responsive.</p>
<p>Dancer2 supports asynchronous programming to help you manage I/O-bound operations more efficiently.</p> <h3>Why Choose Async Over Blocking?</h3>
<p>With async programming, you can handle long-running tasks without blocking the rest of your app. This is useful for:</p>
<ul> <li>Fetching data from an external API.</li> <li>Handling large uploads or downloads.</li> <li>Sending notifications or emails.</li>
</ul> <h3>Choosing the Right PSGI Server</h3>
<p>To use asynchronous programming in Dancer2, your app must be running on a PSGI server that supports event loops, like Twiggy. Such servers can handle async tasks, unlike traditional PSGI servers that utilize forking to handle multiple parallel tasks.</p> <h3>Sending Content Asynchronously</h3>
<p>Dancer2 provides keywords for implementing asynchronous code.</p>
<p><i>content</i></p>
<p>The &quot;content&quot; keyword sets the response content from within a delayed response.</p>
<p><i>delayed</i></p>
<p>Some events at Danceyland, like the grand parade, are worth watching but take some time to complete. Similarly, Dancer2 offers the &quot;delayed&quot; keyword to initiate an asynchronous response, allowing you to deliver long-running results, or handling long-running operations.</p> <h3>done</h3>
<p>Once everything is set, you can use &quot;done&quot; to finalize and send the response to the visitor.</p> <h3>flush</h3>
<p>To send parts of the response incrementally, &quot;flush&quot; allows streaming content to the client in a delayed response without closing the connection.</p> <h3>Example: Asynchronous HTTP Request</h3>
<p>Here’s how you can fetch data asynchronously in Dancer2. Instead of waiting for a response, the request runs in the background and delivers the result when it’s ready:</p>

<pre>    use Dancer2;
    use Future::HTTP;
    get '/fetch-ride-status' =&gt; sub {
        delayed {
            content 'The grand parade is starting!';
            flush;
            http_get('http://parade-status.com/api/v1/floats')-&gt;then( sub {
                my ($body, $headers) = @_;
                content $body;
                flush;
            });
            content 'The grand parade is finished!';
            done;
        };
    };
</pre>
<p>In this example, we fetch the status of a ride asynchronously using &quot;http_get&quot;. The &quot;delayed&quot; keyword defers the response until the background request completes. The $resume callback is used to send the content back to the visitor once the request finishes.</p>
<p>For a deeper dive, check out these fantastic articles on async programming in Dancer2: &lt;https://advent.perldancer.org/2020/22&gt; and &lt;https://advent.perldancer.org/2020/23&gt;.</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
