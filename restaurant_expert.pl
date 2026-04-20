% ============================================================================
% CS152 LBA - Hyderabad Restaurant Expert System
% Residence: At Home Apartments, Kondapur, Hyderabad (Sy.#9, Whitefields)
%
% Sources: Z = Zomato live search | R = Student report (manual) | Z+R = both
%
% Usage:  swipl restaurant_expert.pl
%         ?- start.              % interactive session
%         ?- test_case(1).       % scripted test cases (1, 2, or 3)
% ============================================================================

:- dynamic(known/2).

% ============================================================================
% SECTION 1 - KNOWLEDGE BASE
% restaurant(Id, Cuisine, Budget, Diet, Meals, Distance, Ambiance, Spice,
%            GroupSize, TimeAvailable)
% ============================================================================

% --- Hyderabadi ---
% Z+R | https://www.zomato.com/hyderabad/shah-ghouse-hotel-restaurant-tolichowki
restaurant(shah_ghouse_tolichowki, hyderabadi, under_200, non_veg, [lunch, dinner], short_ride, street_casual, spicy, small_group, quick_bite).
% Z   | https://www.zomato.com/hyderabad/shah-ghouse-hotel-restaurant-gachibowli
restaurant(shah_ghouse_gachibowli, hyderabadi, under_200, non_veg, [lunch, dinner], short_ride, street_casual, spicy, small_group, quick_bite).
% Z+R | https://www.zomato.com/hyderabad/cafe-bahar-basheer-bagh
restaurant(cafe_bahar, hyderabadi, under_200, non_veg, [lunch, dinner], any, street_casual, spicy, small_group, quick_bite).
% Z+R | https://www.zomato.com/hyderabad/paradise-biryani-a-legend-since-1953-1-hitech-city
restaurant(paradise_hitech, hyderabadi, '200_to_500', non_veg, [lunch, dinner], short_ride, family_restaurant, medium, small_group, relaxed).
% Z   | https://www.zomato.com/hyderabad/paradise-biryani-a-legend-since-1953-gachibowli/menu
restaurant(paradise_gachibowli, hyderabadi, '200_to_500', non_veg, [lunch, dinner], short_ride, family_restaurant, medium, small_group, relaxed).
% Z+R | https://www.zomato.com/hyderabad/bawarchi-rtc-x-roads
restaurant(bawarchi, hyderabadi, under_200, non_veg, [lunch, dinner], any, family_restaurant, medium, small_group, relaxed).
% Z+R | https://www.zomato.com/hyderabad/hotel-shadab-ghansi-bazaar
restaurant(shadab, hyderabadi, '200_to_500', non_veg, [lunch, dinner], any, family_restaurant, spicy, small_group, relaxed).
% R   | https://www.zomato.com/hyderabad/restaurants/pista-house
restaurant(pista_house, hyderabadi, '500_to_1000', non_veg, [dinner], any, family_restaurant, medium, large_group, relaxed).
% R   | https://www.tajhotels.com/en-in/taj-falaknuma-palace-hyderabad/restaurants/firdaus/
restaurant(firdaus, hyderabadi, above_1000, non_veg, [dinner], any, fine_dining, medium, small_group, relaxed).

% --- South Indian ---
% Z+R | https://www.zomato.com/hyderabad/ram-ki-bandi-madhapur
restaurant(ram_ki_bandi_madhapur, south_indian, under_200, veg, [breakfast], short_ride, street_casual, medium, small_group, quick_bite).
% Z   | https://www.zomato.com/hyderabad/ram-ki-bandi-kukatpally
restaurant(ram_ki_bandi_kukatpally, south_indian, under_200, veg, [breakfast], short_ride, street_casual, medium, small_group, quick_bite).
% Z+R | https://www.zomato.com/hyderabad/chutneys-1-hitech-city/menu
restaurant(chutneys_hitech, south_indian, '200_to_500', veg, [breakfast, lunch], short_ride, family_restaurant, mild, small_group, relaxed).
% Z   | https://www.zomato.com/hyderabad/chutneys-panjagutta
restaurant(chutneys_panjagutta, south_indian, '200_to_500', veg, [breakfast, lunch], any, family_restaurant, mild, small_group, relaxed).
% R   | https://www.zomato.com/hyderabad/restaurants/mtr
restaurant(mtr, south_indian, '200_to_500', veg, [breakfast, lunch], any, family_restaurant, mild, small_group, relaxed).
% Z+R | https://www.zomato.com/hyderabad/meghana-foods-jubilee-hills
restaurant(meghana_jubilee, south_indian, '200_to_500', non_veg, [lunch, dinner], any, family_restaurant, medium, small_group, relaxed).
% Z   | https://www.zomato.com/hyderabad/meghana-foods-kukatpally
restaurant(meghana_kukatpally, south_indian, '200_to_500', non_veg, [lunch, dinner], short_ride, family_restaurant, medium, small_group, relaxed).
% R   | https://www.zomato.com/hyderabad/restaurants/rayalaseema-ruchulu
restaurant(rayalaseema_ruchulu, south_indian, '200_to_500', non_veg, [lunch, dinner], any, family_restaurant, spicy, small_group, relaxed).

% --- North Indian ---
% Z+R | https://www.zomato.com/hyderabad/jewel-of-nizam-the-golkonda-hotel-masab-tank
restaurant(jewel_of_nizam_masab, north_indian, '500_to_1000', non_veg, [dinner], any, fine_dining, medium, small_group, relaxed).
% Z   | https://www.zomato.com/hyderabad/jewel-of-nizam-the-minar-the-golkonda-resort-gandipet
restaurant(jewel_of_nizam_gandipet, north_indian, above_1000, non_veg, [dinner], any, fine_dining, medium, small_group, relaxed).
% R   | https://www.zomato.com/hyderabad/restaurants/ohris
restaurant(ohris, north_indian, '500_to_1000', non_veg, [dinner], any, family_restaurant, medium, large_group, relaxed).
% R   | https://www.zomato.com/hyderabad/restaurants/tatva
restaurant(tatva, north_indian, '200_to_500', veg, [lunch, dinner], walking, family_restaurant, mild, small_group, relaxed).
% R   | https://www.zomato.com/hyderabad/restaurants/bikanervala
restaurant(bikanervala, north_indian, '200_to_500', veg, [breakfast, lunch, dinner], short_ride, family_restaurant, mild, large_group, quick_bite).

% --- Cafe / Continental ---
% Z+R | https://www.zomato.com/hyderabad/great-cafes  (Concu)
restaurant(concu, cafe_continental, '200_to_500', egg_ok, [breakfast, lunch], walking, cafe, mild, solo, relaxed).
% Z+R | https://www.zomato.com/hyderabad/roastery-coffee-house-1-banjara-hills
restaurant(roastery_banjara, cafe_continental, '500_to_1000', veg, [breakfast, lunch, dinner], any, cafe, mild, solo, relaxed).
% Z   | https://www.zomato.com/hyderabad/roastery-coffee-house-gandipet
restaurant(roastery_gandipet, cafe_continental, '500_to_1000', veg, [breakfast, lunch, dinner], any, cafe, mild, solo, relaxed).
% Z+R | https://www.zomato.com/hyderabad/ironhill-roastery-jubilee-hills
restaurant(ironhill, cafe_continental, '500_to_1000', egg_ok, [lunch, dinner], any, cafe, mild, large_group, relaxed).
% Z+R | https://www.zomato.com/hyderabad/autumn-leaf-cafe-jubilee-hills
restaurant(autumn_leaf, cafe_continental, '500_to_1000', veg, [breakfast, lunch, dinner], any, cafe, mild, small_group, relaxed).

% --- Indo-Chinese ---
% Z+R | https://www.zomato.com/hyderabad/nanking-cr-banjara-hills
restaurant(nanking_banjara, indo_chinese, '200_to_500', non_veg, [lunch, dinner], any, family_restaurant, medium, small_group, relaxed).
% Z   | https://www.zomato.com/hyderabad/nanking-cr-kothaguda
restaurant(nanking_kothaguda, indo_chinese, '200_to_500', non_veg, [lunch, dinner], short_ride, family_restaurant, medium, small_group, relaxed).
% Z+R | https://www.zomato.com/hyderabad/mainland-china-hitech-city
restaurant(mainland_china, indo_chinese, '500_to_1000', non_veg, [lunch, dinner], short_ride, family_restaurant, medium, small_group, relaxed).

% --- Street Food ---
% Z+R | https://www.zomato.com/hyderabad/nimrah-cafe-and-bakery-charminar
restaurant(nimrah_cafe, street_food, under_200, veg, [breakfast, late_night], any, street_casual, mild, solo, quick_bite).
% Z+R | https://www.zomato.com/hyderabad/gokul-chat-koti
restaurant(gokul_chat, street_food, under_200, veg, [dinner, late_night], any, street_casual, spicy, small_group, quick_bite).
% R   | https://www.zomato.com/hyderabad/restaurants/eat-street
restaurant(eat_street, street_food, under_200, non_veg, [dinner, late_night], any, street_casual, spicy, large_group, quick_bite).
% R   | https://www.google.com/maps/search/shawarma+tolichowki+hyderabad
restaurant(shawarma_tolichowki, street_food, under_200, non_veg, [dinner, late_night], short_ride, street_casual, spicy, solo, quick_bite).
% R   | https://www.google.com/maps/search/mandi+point+kondapur+hyderabad
restaurant(mandi_point, street_food, under_200, non_veg, [dinner, late_night], short_ride, street_casual, medium, large_group, quick_bite).


% ============================================================================
% SECTION 2 - DISPLAY NAMES (for user-facing output)
% ============================================================================

name(shah_ghouse_tolichowki,   'Shah Ghouse (Tolichowki)').
name(shah_ghouse_gachibowli,   'Shah Ghouse (Gachibowli)').
name(cafe_bahar,               'Cafe Bahar (Basheer Bagh)').
name(paradise_hitech,          'Paradise (Hitech City)').
name(paradise_gachibowli,      'Paradise (Gachibowli)').
name(bawarchi,                 'Bawarchi (RTC X Roads)').
name(shadab,                   'Hotel Shadab (Ghansi Bazaar)').
name(pista_house,              'Pista House (Himayatnagar)').
name(firdaus,                  'Firdaus (Taj Falaknuma Palace)').
name(ram_ki_bandi_madhapur,    'Ram ki Bandi (Madhapur)').
name(ram_ki_bandi_kukatpally,  'Ram ki Bandi (Kukatpally)').
name(chutneys_hitech,          'Chutneys (Hitech City)').
name(chutneys_panjagutta,      'Chutneys (Panjagutta)').
name(mtr,                      'MTR / Minerva Coffee Shop (Nampally)').
name(meghana_jubilee,          'Meghana Foods (Jubilee Hills)').
name(meghana_kukatpally,       'Meghana Foods (Kukatpally)').
name(rayalaseema_ruchulu,      'Rayalaseema Ruchulu (Jubilee Hills)').
name(jewel_of_nizam_masab,     'Jewel of Nizam (Golkonda Hotel, Masab Tank)').
name(jewel_of_nizam_gandipet,  'Jewel of Nizam (Golkonda Resort, Gandipet)').
name(ohris,                    'Ohri\'s (Lakdi Ka Pul)').
name(tatva,                    'Tatva (Kondapur)').
name(bikanervala,              'Bikanervala (Ameerpet)').
name(concu,                    'Concu (Kondapur/Jubilee Hills)').
name(roastery_banjara,         'Roastery Coffee House (Banjara Hills)').
name(roastery_gandipet,        'Roastery Coffee House (Gandipet)').
name(ironhill,                 'Ironhill Roastery (Jubilee Hills)').
name(autumn_leaf,              'Autumn Leaf Cafe (Jubilee Hills)').
name(nanking_banjara,          'Nanking CR (Banjara Hills)').
name(nanking_kothaguda,        'Nanking CR (Kothaguda)').
name(mainland_china,           'Mainland China (Hitech City)').
name(nimrah_cafe,              'Nimrah Cafe & Bakery (Charminar)').
name(gokul_chat,               'Gokul Chat (Koti)').
name(eat_street,               'Eat Street (NTR Garden)').
name(shawarma_tolichowki,      'Shawarma Stalls (Tolichowki)').
name(mandi_point,              'Mandi Point (Kondapur/Madhapur)').


% ============================================================================
% SECTION 3 - ASKABLE DECLARATIONS
% askable(Attribute, Prompt, ValidOptions)
% ============================================================================

askable(cuisine, 'Which cuisine?',
    [hyderabadi, south_indian, north_indian, cafe_continental, indo_chinese, street_food]).
askable(budget, 'Budget per person (INR)?',
    [under_200, '200_to_500', '500_to_1000', above_1000]).
askable(dietary_pref, 'Dietary preference?',
    [veg, non_veg, egg_ok]).
askable(meal, 'Which meal?',
    [breakfast, lunch, dinner, late_night]).
askable(distance, 'How far are you willing to travel from Kondapur?',
    [walking, short_ride, any]).
askable(ambiance, 'Preferred ambiance?',
    [street_casual, cafe, family_restaurant, fine_dining]).
askable(spice_level, 'Spice tolerance?',
    [mild, medium, spicy]).
askable(group_size, 'Group size?',
    [solo, small_group, large_group]).
askable(time_available, 'How much time do you have?',
    [quick_bite, relaxed]).


% ============================================================================
% SECTION 4 - DISTANCE SEMANTICS
% Restaurant tag = MINIMUM willingness required to reach it
% User preference = MAXIMUM willingness (user will travel this far or less)
% distance_ok(RestaurantTag, UserPreference)
% ============================================================================

distance_ok(walking,    walking).
distance_ok(walking,    short_ride).
distance_ok(walking,    any).
distance_ok(short_ride, short_ride).
distance_ok(short_ride, any).
distance_ok(any,        any).


% ============================================================================
% SECTION 5 - USER INTERACTION
% ask/2 caches answers in known/2 so each question is asked at most once
% ============================================================================

ask(Attr, Val) :-
    known(Attr, KnownVal), !,
    KnownVal = Val.
ask(Attr, Val) :-
    askable(Attr, Prompt, Options),
    read_option(Prompt, Options, Answer),
    assertz(known(Attr, Answer)),
    Answer = Val.

read_option(Prompt, Options, Answer) :-
    format('~n~w~n', [Prompt]),
    print_numbered(Options, 1),
    format('  Enter option number: '),
    read(N),
    ( integer(N), nth1(N, Options, Answer)
    ->  true
    ;   length(Options, Max),
        format('  Invalid. Enter a number 1-~w.~n', [Max]),
        read_option(Prompt, Options, Answer)
    ).

print_numbered([], _).
print_numbered([H|T], N) :-
    format('  ~w. ~w~n', [N, H]),
    N1 is N + 1,
    print_numbered(T, N1).

gather_answers :-
    ask(cuisine, _),
    ask(budget, _),
    ask(dietary_pref, _),
    ask(meal, _),
    ask(distance, _),
    ask(ambiance, _),
    ask(spice_level, _),
    ask(group_size, _),
    ask(time_available, _).


% ============================================================================
% SECTION 6 - MATCHING LOGIC
% match(Id, RelaxedSet) succeeds if restaurant Id satisfies every user
% constraint EXCEPT those listed in RelaxedSet.
% Hard constraints (never relaxed): cuisine, budget, dietary_pref, meal.
% Soft constraints (relaxable):     distance, ambiance, spice, group, time.
% ============================================================================

match(Id, Relaxed) :-
    restaurant(Id, Cuisine, Budget, Diet, Meals, RDist, Amb, Spice, Group, Time),
    known(cuisine, Cuisine),
    known(budget, Budget),
    known(dietary_pref, Diet),
    known(meal, UserMeal), member(UserMeal, Meals),
    check_soft(distance,       Relaxed, RDist),
    check_soft(ambiance,       Relaxed, Amb),
    check_soft(spice_level,    Relaxed, Spice),
    check_soft(group_size,     Relaxed, Group),
    check_soft(time_available, Relaxed, Time).

check_soft(Attr, Relaxed, _) :-
    member(Attr, Relaxed), !.
check_soft(distance, _, RDist) :- !,
    known(distance, UserDist),
    distance_ok(RDist, UserDist).
check_soft(Attr, _, Val) :-
    known(Attr, Val).


% ============================================================================
% SECTION 7 - RELAXATION FALLBACK
% Drop soft constraints in priority order if no exact match exists.
% Explore subsets of soft constraints in increasing size (1, then 2, ...)
% and commit to the first subset that yields at least one match.
% ============================================================================

soft_priority([spice_level, time_available, group_size, ambiance, distance]).

relax_and_match(Ids, Relaxed) :-
    soft_priority(Softs),
    length(Softs, Max),
    between(1, Max, N),
    choose_n(N, Softs, Relaxed),
    findall(Id, match(Id, Relaxed), Ids),
    Ids \= [], !.

% choose_n(N, List, Subset) - enumerate N-element subsets preserving order.
choose_n(0, _, []).
choose_n(N, [H|T], [H|R]) :- N > 0, N1 is N - 1, choose_n(N1, T, R).
choose_n(N, [_|T], R)     :- N > 0, choose_n(N, T, R).


% ============================================================================
% SECTION 8 - MAIN ENTRY AND OUTPUT
% ============================================================================

start :- recommend.

recommend :-
    retractall(known(_, _)),
    nl,
    format('=============================================================~n'),
    format(' Hyderabad Restaurant Expert System - CS152 LBA~n'),
    format(' Residence: Kondapur. Please answer 9 questions.~n'),
    format('=============================================================~n'),
    gather_answers,
    show_results.

show_results :-
    findall(Id, match(Id, []), Direct),
    ( Direct \= []
    ->  report_exact(Direct)
    ;   ( relax_and_match(Ids, Relaxed)
        ->  report_relaxed(Ids, Relaxed)
        ;   report_no_match
        )
    ).

report_exact(Ids) :-
    nl,
    length(Ids, L),
    format('=== ~w exact match(es) found ===~n', [L]),
    forall(member(Id, Ids), print_restaurant(Id)).

report_relaxed(Ids, Relaxed) :-
    nl,
    length(Ids, L),
    format('=== No exact match. ~w result(s) after relaxing: ~w ===~n',
           [L, Relaxed]),
    forall(member(Id, Ids), print_restaurant(Id)).

report_no_match :-
    nl,
    format('=== No restaurants match, even after relaxing all soft constraints. ===~n'),
    format('Try broadening one of your hard constraints (cuisine, budget, dietary, meal).~n').

print_restaurant(Id) :-
    name(Id, Name),
    format('   - ~w   [id: ~w]~n', [Name, Id]).


% ============================================================================
% SECTION 9 - SCRIPTED TEST HARNESS (for report documentation)
% Usage:  ?- test_case(1).     ?- test_case(2).     ?- test_case(3).
% Bypasses interactive prompts by pre-asserting answers.
% ============================================================================

test_case(N) :-
    retractall(known(_, _)),
    test_inputs(N, Inputs),
    forall(member(Attr-Val, Inputs), assertz(known(Attr, Val))),
    nl,
    format('--- Test Case ~w ---~n', [N]),
    forall(member(Attr-Val, Inputs), format('  ~w = ~w~n', [Attr, Val])),
    show_results.

% Test 1: multi-match happy path (expect Ram ki Bandi x2)
test_inputs(1, [
    cuisine-south_indian, budget-under_200, dietary_pref-veg,
    meal-breakfast, distance-short_ride, ambiance-street_casual,
    spice_level-medium, group_size-small_group, time_available-quick_bite
]).

% Test 2: unique fine-dining match (expect Firdaus)
test_inputs(2, [
    cuisine-hyderabadi, budget-above_1000, dietary_pref-non_veg,
    meal-dinner, distance-any, ambiance-fine_dining,
    spice_level-medium, group_size-small_group, time_available-relaxed
]).

% Test 3: triggers relaxation fallback (expect Tatva after relaxing time_available)
test_inputs(3, [
    cuisine-north_indian, budget-'200_to_500', dietary_pref-veg,
    meal-dinner, distance-walking, ambiance-family_restaurant,
    spice_level-mild, group_size-small_group, time_available-quick_bite
]).
