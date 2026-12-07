let viewAll=()=>{
    document.querySelector("#destination").innerHTML=`
            <div id="destination-list">
                <div class="dest">
                    <img src="images/hundrufall3.avif" class="destimg">
                    <h4 id="Hundru">Hundru Falls, Ranchi</h4>
                    <h5>From 1999/-</h5>
                </div>
                <div class="dest">
                    <img src= "images/Dassam_fall.avif"  class="destimg">
                    <h4>Dassam Falls, Ranchi</h4>
                    <h5>From 1999/-</h5>
                </div>
                <div class="dest">
                    <img src="images/betla-national-park.jpg" class="destimg">
                    <h4 id="Betla">Betla National Park, Latehar</h4>
                    <h5>From 2699/-</h5>
                </div>
                <div class="dest">
                    <img src="images/dalma-1.jpg" class="destimg">
                    <h4>Dalma Wildlife Sanctuary, Jamshedpur</h4>
                    <h5>From 2999/-</h5>
                </div>
                <div class="dest">
                    <img src="images/Maithon0.webp" class="destimg">
                    <h4 id="Maithon">Maithon Dam, Dhanbad</h4>
                    <h5>From 2499/-</h5>
                </div>
                <div class="dest">
                    <img src="images/chandil_dam.jpg" class="destimg">
                    <h4>Chandil Dam, Chandil</h4>
                    <h5>From 2499/-</h5>
                </div>
                <div class="dest">
                    <img src="images/deghar2.webp" class="destimg">
                    <h4 id="Baidyanath">Baidyanath Dham, Deoghar</h4>
                    <h5>From 3499/-</h5>
                </div>
                <div class="dest">
                    <img src="images/rajappa1.webp" class="destimg">
                    <h4>Chhinnamasta Temple, Rajrappa</h4>
                    <h5>From 2999/-</h5>
                </div>
                <div class="dest">
                    <img src="images/Jagannath2.jpg" class="destimg">
                    <h4>Jagannath Temple, Ranchi</h4>
                    <h5>From 2499/-</h5>
                </div>
            </div>`;     
}
const view=document.querySelector("#all");
view.addEventListener("click", viewAll);
// all the waterfalls which are avilable in  jharkhand details are given belo:-
let view_Waterfalls=()=>{
    document.querySelector("#destination").innerHTML=`
            <div id="destination-list">    
                <div class="dest">
                    <img src="images/hundrufall3.avif" class="destimg">
                    <h4 id="Hundru">Hundru Falls, Ranchi</h4>
                    <h5>From 1999/-</h5>
                </div>
                <div class="dest">
                    <img src="images/Dassam_fall.avif"   class="destimg">
                    <h4>Dassam Falls, Ranchi</h4>
                    <h5>From 1999/-</h5>
                </div>
                <div class="dest">
                    <img src="images/sita-falls.jpg" class="destimg">
                    <h4>Sita Falls, Giridih</h4>
                    <h5>From 1999/-</h5>
                </div>
            </div>`;    
}
const Water=document.querySelector("#Waterfall");
Water.addEventListener("click", view_Waterfalls);
// all the wildlife which are avilable in  jharkhand details are given belo:-
let view_Wildlife=()=>{
    document.querySelector("#destination").innerHTML=`
    <div id="destination-list">
        <div class="dest">
            <img src="images/betla-national-park.jpg" class="destimg">
            <h4 id="Betla">Betla National Park, Latehar</h4>
            <h5>From 2699/-</h5>
        </div>
        <div class="dest">
            <img src="images/dalma-1.jpg" class="destimg">
            <h4>Dalma Wildlife Sanctuary, Jamshedpur</h4>
            <h5>From 2999/-</h5>
        </div>
    </div>`;
}
const Wild=document.querySelector("#Wild");
Wild.addEventListener("click", view_Wildlife);
// all the Dams which are avilable in  jharkhand details are given belo:-
let view_Dams=()=>{
    document.querySelector("#destination").innerHTML=`
    <div id="destination-list">
                <div class="dest">
                    <img src="images/Maithon0.webp" class="destimg">
                    <h4 id="Maithon">Maithon Dam, Dhanbad</h4>
                    <h5>From 2499/-</h5>
                </div>
                <div class="dest">
                    <img src="images/chandil_dam.jpg" class="destimg">
                    <h4>Chandil Dam, Chandil</h4>
                    <h5>From 2499/-</h5>
                </div>    
    </div>`;
}
const Dams=document.querySelector("#Dam")
Dams.addEventListener("click", view_Dams);
// all the Temples which are avilable in  jharkhand details are given belo:-
let view_temples=()=>{
    document.querySelector("#destination").innerHTML=`
    <div id="destination-list">
        <div class="dest">
                    <img src="images/deghar2.webp" class="destimg">
                    <h4 id="Baidyanath">Baidyanath Dham, Deoghar</h4>
                    <h5>From 3499/-</h5>
                </div>
                <div class="dest">
                    <img src="images/rajappa1.webp" class="destimg">
                    <h4>Chhinnamasta Temple, Rajrappa</h4>
                    <h5>From 2999/-</h5>
                </div>
                <div class="dest">
                    <img src="images/Jagannath2.jpg" class="destimg">
                    <h4>Jagannath Temple, Ranchi</h4>
                    <h5>From 2499/-</h5>
                </div>
                <div class="dest">
                    <img src="images/parasnath1.webp" class="destimg">
                    <h4>Parasnath Temple, Girihid</h4>
                    <h5>From 2499/-</h5>
                </div>    
    </div>`;
}
const Temple=document.querySelector("#Temple").addEventListener("click", view_temples);