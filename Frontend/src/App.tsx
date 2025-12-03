import { BrowserRouter, Routes, Route} from "react-router-dom";
import { Layout } from "./components/Layouts/Layout";
import { Library } from "./components/Pages/Library";
import { NavBar } from "./components/NavBar";
import { Chat } from "./components/Chat";
function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<NavBar />} />
          <Route path="library" element={<Library />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
